import { useEffect, useRef, useState } from 'react'
import { ArticleListings } from './SourceListings'
import reviewedListings from 'virtual:reviewed-listings'
import { Link, useSearchParams, useNavigate } from 'react-router-dom'
import { ScanRegionReview, ScanText } from './ScanRegionReview'
import { type ArticleDoc, type Availability, type Block, type ScanData, type VerificationStatus, articlePath, dateOf, issuePath, sourceUrl, tocPath, pageForRegion, sourcePageLabel } from './data'

export const availabilityLabel = (state: Availability) => ({ readable: '읽기 가능', partial: '일부 복원', 'image-only': '스캔만 있음', failed: '복원 시도 실패', unresolved: '복원 상태 미확인' })[state]
export const verificationLabel = (state: VerificationStatus) => ({ unreviewed: '미검토', 'sample-reviewed': '범위를 정해 검토', 'fully-reviewed': '전체 검토' })[state]
export const regionPath = (articleId: string, regionId: string) => `${articlePath(articleId)}?region=${encodeURIComponent(regionId)}`
export const sectionPath = (articleId: string, blockId: string) => `${articlePath(articleId)}?section=${encodeURIComponent(blockId)}`
const regionKindLabel = (kind: string) => ({ prose: '본문', code: '코드', figure: '그림 · 표', caption: '설명', title: '제목', byline: '글쓴이', 'section-label': '절 제목', other: '표 · 기타' })[kind] || '영역'
const downloadLabel = (path: string) => ({ 'article.txt': '전체 글 · UTF-8', 'listing.txt': '코드 목록 · UTF-8' })[path.split('/').pop()!] || path.split('/').pop()!
const blockText = (block: Block) => block.paragraphs.map(p => p.runs.map(r => r.type === 'text' ? r.text : '').join('') + (p.terminated ? '\n' : '')).join('')

export function ScanReview({ scan }: { scan: ScanData }) {
  return <section className="scan-review" aria-label="복원 및 검토 상태">
    <p><strong>복원: {availabilityLabel(scan.availability)}</strong><span>검토: {verificationLabel(scan.verification.status)}</span></p>
    {scan.availability === 'partial' && <p>일부 본문을 복원했습니다. 빠진 부분과 판독이 어려운 곳은 아래 기록과 스캔에서 확인하세요.</p>}
    {scan.availability === 'image-only' && <p>읽기 본문은 준비되지 않았습니다. 아래 스캔 영역을 열어 원문을 볼 수 있습니다.</p>}
    {scan.availability === 'failed' && <p>본문 복원 시도가 성공하지 못했습니다. 이 상태만으로 원문이 없다고 판단할 수 없습니다.</p>}
    {scan.availability === 'unresolved' && <p>본문 복원 상태를 아직 확인하지 못했습니다.</p>}
    {scan.gaps.length > 0 && <details className="notice"><summary>남아 있는 불확실성 · {scan.gaps.length}건</summary><ul>{scan.gaps.map((gap, i) => <li key={i}>{gap}</li>)}</ul></details>}
    <details className="source-note"><summary>검토 범위와 교정 기록</summary>
      <p>검토한 스캔 영역: {scan.verification.reviewed_region_ids.join(', ') || '없음'}</p>
      {[...scan.verification.evidence, ...scan.verification.uncertainties].map((note, i) => <p key={i}>{note}</p>)}
      {scan.corrections.map(pin => <p key={pin.path}><a href={sourceUrl(pin.path)} target="_blank" rel="noreferrer">교정 기록 열기</a></p>)}
    </details>
  </section>
}

export function ScanArticle({ doc }: { doc: ArticleDoc }) {
  const scan = doc.scan!
  const article = doc.article
  const articleListings = reviewedListings[article.article_id] || []
  const renderListings = (anchor?: string) => articleListings.filter(entry => entry.blocks[0] === anchor).map(entry => <div key={entry.file}>
    <a href={'data:text/plain;charset=utf-8,' + encodeURIComponent(entry.text)} download={entry.file}>{entry.file}</a>
    <pre onCopy={event => {
      const code = event.currentTarget.querySelector('code')
      const selection = window.getSelection()
      if (!code || !selection || selection.rangeCount !== 1) return
      const range = selection.getRangeAt(0)
      if (range.toString() === entry.text && code.contains(range.commonAncestorContainer)) {
        event.clipboardData.setData('text/plain', entry.text)
        event.preventDefault()
      }
    }}><code>{entry.text}</code></pre>
  </div>)
  const bylineBlock = doc.blocks.find(b => b.type === 'byline' && article.byline && blockText(b).includes(article.byline))
  const byline = bylineBlock ? blockText(bylineBlock) : article.byline
  const [params] = useSearchParams()
  const navigate = useNavigate()
  const [zoomed, setZoomed] = useState(false)
  const regionId = params.get('region')
  const sectionId = params.get('section')
  const section = doc.blocks.find(b => b.scanBlockId === sectionId && (b.type === 'title' || b.type === 'heading'))
  const region = scan.regions.find(r => r.id === regionId)
  const focus = useRef<HTMLElement>(null)
  useEffect(() => {
    if (regionId) { setZoomed(false); focus.current?.focus(); window.scrollTo(0, 0) }
  }, [regionId])
  useEffect(() => {
    if (!regionId && section) {
      const target = document.getElementById(section.id)
      target?.focus({ preventScroll: true })
      // Jump directly so lazy figures crossed during smooth scrolling cannot
      // move the destination before the animation finishes.
      target?.scrollIntoView({ block: 'start', behavior: 'instant' })
    } else if (!regionId && sectionId) {
      window.scrollTo(0, 0)
    }
  }, [regionId, sectionId, section])
  const regionLinks = (ids: string[]) => <p className="scan-links">{ids.map(id => <Link key={id} to={regionPath(article.article_id, id)}>원문 스캔 {id}</Link>)}</p>
  if (regionId) {
    const page = pageForRegion(scan.pages, region)
    return <section className="page-content scan-evidence" tabIndex={-1} ref={focus}>
      <Link to={articlePath(article.article_id)}>← {article.title} 본문</Link>
      <h1>{region ? `${page?.printed_page || (page && 'pdf_page' in page ? page.pdf_page : '')}쪽 원문 대조` : '스캔 영역을 찾을 수 없습니다'}</h1>
      {region && <>
        <nav className="region-navigation" aria-label="스캔 검토 이동">
          {scan.regions.indexOf(region) > 0 && <Link to={regionPath(article.article_id, scan.regions[scan.regions.indexOf(region) - 1].id)}>← 이전 영역</Link>}
          <label>쪽 / 영역 <select value={region.id} onChange={e => navigate(regionPath(article.article_id, e.target.value))}>{scan.regions.map((r, i) => <option key={r.id} value={r.id}>{pageForRegion(scan.pages, r)?.printed_page || '?'}쪽 · {i + 1}/{scan.regions.length} · {regionKindLabel(r.kind)}</option>)}</select></label>
          {scan.regions.indexOf(region) < scan.regions.length - 1 && <Link to={regionPath(article.article_id, scan.regions[scan.regions.indexOf(region) + 1].id)}>다음 영역 →</Link>}
        </nav>
        <p>{sourcePageLabel(page)} · 인쇄 {page?.printed_page || '미상'}쪽 · {verificationLabel(scan.verification.status)}</p>
        <div className="region-comparison"><section aria-label="원문 스캔">
          <h2>원문 스캔</h2>
          {region.asset ? <><p className="region-image-actions"><button type="button" aria-pressed={zoomed} onClick={() => setZoomed(v => !v)}>{zoomed ? '화면에 맞추기' : '확대해서 보기'}</button> <a href={sourceUrl(region.asset.path)} target="_blank" rel="noreferrer">원본 크기로 열기</a> · <a href={sourceUrl(region.asset.path)} download>스캔 내려받기</a></p>
            <div className={`scan-image-scroll review-image${zoomed ? ' zoomed' : ''}`}><img src={sourceUrl(region.asset.path)} alt={`${article.title} 원문 영역 ${region.id}`} /></div></> : <p className="notice">이 영역의 스캔 이미지는 준비되지 않았습니다.</p>}
        </section><ScanRegionReview key={region.id} doc={doc} regionId={region.id} /></div>
      </>}

    </section>
  }
  const readable = scan.availability === 'readable' || scan.availability === 'partial'
  return <article className="article-view page-content scan-article">
    <div className="page-heading"><p className="eyebrow"><Link to={issuePath(article.issue_id)}>{dateOf(article.issue_id)}</Link> · 스캔 복원</p>
      <h1>{article.title}</h1><p className="metadata">{byline}{article.page !== null && `${byline ? ' · ' : ''}${article.page}쪽`}</p>
      {article.tocEntryId && <Link to={tocPath(article.issue_id, article.tocEntryId)}>차례 항목으로</Link>}
    </div>
    <ArticleListings key={article.article_id} articleId={article.article_id} />
    <ScanReview scan={scan} />
    {scan.regions.length > 0 && <p className="review-start"><Link to={regionPath(article.article_id, scan.regions[0].id)}>원문과 나란히 검토하기 →</Link><span>쪽과 영역을 넘기며 교정문 · 원문 · 교정 전 OCR를 확인합니다.</span></p>}
    {sectionId && !section && <p className="notice">요청한 절을 찾을 수 없습니다. 아래 본문과 차례를 확인하세요.</p>}
    <nav className="article-actions" aria-label="스캔 글 자료">
      {scan.downloads.filter(pin => pin.path.split('/').pop()?.toLowerCase() !== 'raw-ocr.zip').map(pin => <a key={pin.path} href={sourceUrl(pin.path)} download>{articleListings.length && pin.path.endsWith('/listing.txt') ? '인쇄 줄바꿈 원문 · UTF-8' : downloadLabel(pin.path)}</a>)}
      {scan.packagePath && <a href={sourceUrl(scan.packagePath)} target="_blank" rel="noreferrer">복원 기록</a>}
      <a href="#scan-regions" onClick={e => { e.preventDefault(); document.getElementById('scan-regions')?.scrollIntoView() }}>스캔 영역 목록</a>
    </nav>
    {readable && <div className="article-body">{doc.blocks.map(block => {
      if (block.type === 'spacing' || block === bylineBlock) return null
      if (block.scanFigureId) {
        const figure = scan.figures.find(f => f.id === block.scanFigureId)
        if (!figure) return null
        const image = `${scan.packagePath.replace(/article\.json$/, '')}${figure.asset.path}`
        return <figure key={block.id} id={block.id} className="scan-figure">
          <Link to={regionPath(article.article_id, figure.region_ids[0])}><img src={sourceUrl(image)} loading="lazy" alt={figure.caption || `${article.title} 원문 그림`} /></Link>
          {figure.caption && <figcaption>{figure.caption}</figcaption>}{regionLinks(figure.region_ids)}
          {figure.region_ids.map(id => renderListings('figure:' + id))}
        </figure>
      }
      const listings = articleListings.filter(entry => entry.blocks.includes(block.scanBlockId || ''))
      const text = blockText(block)
      const paragraphListing = block.type === 'paragraph' && listings.some(entry =>
        entry.blocks.length === 1 && entry.text.replace(/\n$/, '') === text)
      const codeBlock = block.preformatted || paragraphListing
      return <section key={block.id} id={block.id} tabIndex={-1} className={codeBlock ? 'code-section' : 'scan-text'} data-scan-block={block.scanBlockId}>
        {codeBlock ? (listings.length ? null : <pre><code>{text}</code></pre>) : block.type === 'heading' || block.type === 'title' ? <h2>{text}</h2> : <ScanText text={text} />}
        {renderListings(block.scanBlockId)}
        {regionLinks(block.regionIds || [])}
      </section>
    })}</div>}
    <section id="scan-regions" className="scan-region-list"><h2>원문 스캔 영역</h2>
      <p>영역을 선택하면 해당 스캔을 불러옵니다. 인쇄 쪽수와 PDF 쪽수는 다를 수 있습니다.</p>
      {scan.regions.length ? <ul>{scan.regions.map(r => { const p = pageForRegion(scan.pages, r); return <li key={r.id}>
        <Link to={regionPath(article.article_id, r.id)}>{r.id} · 인쇄 {p?.printed_page || '미상'}쪽 / {sourcePageLabel(p)}</Link>{!r.asset && ' · 이미지 없음'}
      </li> })}</ul> : <p>확인된 스캔 영역이 없습니다.</p>}
    </section>
    <details className="source-note"><summary>출처 기록</summary><p>스캔을 바탕으로 복원한 글입니다. 교정 전 OCR와 교정 내용은 별도로 보존합니다.</p>
      {scan.packagePath && <a href={sourceUrl(scan.packagePath)} target="_blank" rel="noreferrer">기사·스캔 기록 열기</a>}
    </details>
  </article>
}
