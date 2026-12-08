import { useEffect, useState } from 'react'
import { load } from './data'

export function useDocument<T>(path: string | null) {
  const [state, setState] = useState<{ value?: T; error?: string; loading: boolean }>({ loading: true })
  const [retry, setRetry] = useState(0)
  useEffect(() => {
    if (!path) { setState({ loading: false }); return }
    const controller = new AbortController()
    setState({ loading: true })
    load<T>(path, controller.signal).then(value => setState({ value, loading: false }), error => {
      if (!controller.signal.aborted) setState({ error: String(error), loading: false })
    })
    return () => controller.abort()
  }, [path, retry])
  return { ...state, retry: () => setRetry(n => n + 1) }
}
