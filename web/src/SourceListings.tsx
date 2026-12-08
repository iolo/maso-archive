import { useEffect, useRef, useState } from 'react'
import { Link, useSearchParams } from 'react-router-dom'
import routes from 'virtual:listing-routes'
import { articlePath } from './data'
import { useDocument } from './useDocument'

type Summary = { key: string; title: string; label: string; route: string; filenames: string[] }
type Form = { filename: string; role: string; text: string; notes: string[] }
type Region = { region: string; page_index: number; printed_page: number | string | null; address_range?: string[]; printed_row_range?: number[] }
type Witness = { medium: string; route: string; package: string; availability: string; regions: Region[]; forms: Form[] }
type Listing = Summary & { kind: string; language: string | null; machine: string | null; printedNames: string[]; notes: string[]; witnesses: Witness[] }

export const hasSourceIndex = Object.keys(routes).length > 0
const listingPath = (row: Summary, route = row.route) => articlePath(route) + '?listing=' + encodeURIComponent(row.key)

function State({ error, retry }: { error?: string; retry: () => void }) {
  return error ? <p role="alert">{error} <button onClick={retry}>다시 시도</button></p> : <p role="status">불러오는 중…</p>
}

export function SourceIndex() {
  const doc = useDocument<{ listings: Summary[] }>('source-listings/index.json')
  const [params, setParams] = useSearchParams()
  const query = params.get('q') || ''
  const volume = params.get('volume') || ''
  const rows = doc.value?.listings || []
  const search = query.trim().toLocaleLowerCase()
  const matches = rows.filter(row => (!volume || row.key.startsWith(volume + '/')) &&
    [row.key, row.title, row.label, ...row.filenames].some(value => value.toLocaleLowerCase().includes(search)))
  const size = 75
  const page = Math.min(Math.max(1, Number.parseInt(params.get('page') || '1') || 1), Math.max(1, Math.ceil(matches.length / size)))
  function change(name: string, value: string) {
    const next = new URLSearchParams(params)
    next.delete('page')
    if (value) next.set(name, value)
    else next.delete(name)
    setParams(next, { replace: name === 'q' })
  }
  return <section className="page-content"><h1>소스 목록</h1>
    <label>발행호 <select value={volume} onChange={e => change('volume', e.target.value)}><option value="">전체</option>
      {[...new Set(rows.map(r => r.key.split('/')[0]))].map(v => <option key={v}>{v}</option>)}</select></label>{' '}
    <label>글 제목 · 목록 이름 · 파일명 <input type="search" value={query} onChange={e => change('q', e.target.value)} /></label>
    {!doc.value ? <State {...doc} /> : <><p>{matches.length.toLocaleString()}건</p><ol start={(page - 1) * size + 1}>
      {matches.slice((page - 1) * size, page * size).map(r => <li key={r.key}><Link to={listingPath(r)}>{r.key.split('/')[0]} · {r.title} · {r.label}</Link></li>)}</ol>
      {matches.length > size && <nav aria-label="결과 페이지"><button disabled={page === 1} onClick={() => change('page', String(page - 1))}>이전</button> {page} / {Math.ceil(matches.length / size)} <button disabled={page * size >= matches.length} onClick={() => change('page', String(page + 1))}>다음</button></nav>}</>}
  </section>
}

function SourceForm({ form }: { form: Form }) {
  const [status, setStatus] = useState('')
  const [url, setUrl] = useState('')
  useEffect(() => {
    const href = URL.createObjectURL(new Blob([form.text], { type: 'text/plain;charset=utf-8' }))
    setUrl(href)
    return () => URL.revokeObjectURL(href)
  }, [form.text])
  async function copy() {
    try { await navigator.clipboard.writeText(form.text); setStatus('복사했습니다.') }
    catch { setStatus('복사할 수 없습니다. 다운로드를 이용하세요.') }
  }
  return <section className="source-form"><h4>{form.filename} · {form.role}</h4>
    {form.notes.map(note => <p className="notice" key={note}>{note}</p>)}
    <button onClick={copy}>소스 복사</button>{' '}<a href={url || undefined} download={form.filename}>다운로드</a> <span role="status">{status}</span>
    <pre><code>{form.text}</code></pre></section>
}

function ListingView({ entry, articleId, selected }: { entry: Listing; articleId: string; selected: boolean }) {
  const ref = useRef<HTMLDetailsElement>(null)
  const [open, setOpen] = useState(selected)
  useEffect(() => {
    if (selected && ref.current) {
      ref.current.open = true
      ref.current.scrollIntoView({block: 'start'})
    }
  }, [selected])
  return <details ref={ref} open={open} onToggle={e => setOpen(e.currentTarget.open)}>
    <summary>{entry.label} · {entry.language || entry.kind}</summary>
    {open && <>{(entry.machine || entry.printedNames.length > 0) && <p>{[entry.machine, ...entry.printedNames].filter(Boolean).join(' · ')}</p>}<Link to={listingPath(entry, articleId)}>이 목록의 링크</Link>
      {entry.notes.map(note => <p className="notice" key={note}>{note}</p>)}
      {entry.witnesses.map(w => <section key={w.package}><h4>{w.medium === 'pdf' ? 'PDF' : '스캔'} · {w.availability === 'image only' ? '원본 이미지' : '복원 자료'}</h4>
        {w.forms.map(f => <SourceForm key={f.filename} form={f} />)}
        <details open={w.availability === 'image only'}><summary>원문 영역 ({w.regions.length})</summary><ol>
          {w.regions.map(r => <li key={r.region}><Link to={articlePath(w.route) + '?region=' + encodeURIComponent(r.region)}>{r.printed_page != null ? r.printed_page + '쪽' : '원본 인덱스 ' + r.page_index} · {r.region}</Link> {r.address_range?.join('–') || r.printed_row_range?.join('–')}</li>)}</ol></details>
      </section>)}</>}
  </details>
}

export function ArticleListings({ articleId }: { articleId: string }) {
  const group = routes[articleId]
  const doc = useDocument<{ listings: Listing[] }>(group ? 'source-listings/' + group + '.json' : null)
  const [params] = useSearchParams()
  if (!group) return null
  return <section className="paper-listings"><h2>소스 목록</h2>
    {doc.value ? doc.value.listings.map(entry => <ListingView key={entry.key} entry={entry} articleId={articleId} selected={params.get('listing') === entry.key} />) : <State {...doc} />}
  </section>
}
