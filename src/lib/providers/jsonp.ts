/** JSONP-Aufruf für APIs ohne CORS (z. B. Deezer). Mit Timeout und Abbruch. */
export function jsonp<T>(url: string, signal?: AbortSignal, timeoutMs = 10000): Promise<T> {
  return new Promise((resolve, reject) => {
    const cb = `__noir_cb_${Math.random().toString(36).slice(2)}`
    const s = document.createElement('script')
    const w = window as unknown as Record<string, unknown>
    let done = false
    const finish = () => {
      done = true
      clearTimeout(timer)
      // Callback als No-op stehen lassen, falls die Antwort doch noch kommt
      w[cb] = () => delete w[cb]
      s.remove()
    }
    const timer = setTimeout(() => {
      if (done) return
      finish()
      reject(new Error('Zeitüberschreitung'))
    }, timeoutMs)
    w[cb] = (data: T) => {
      if (done) return
      finish()
      resolve(data)
    }
    s.onerror = () => {
      if (done) return
      finish()
      reject(new Error('nicht erreichbar'))
    }
    signal?.addEventListener('abort', () => {
      if (done) return
      finish()
      reject(new DOMException('aborted', 'AbortError'))
    })
    s.src = `${url}${url.includes('?') ? '&' : '?'}callback=${cb}`
    document.head.appendChild(s)
  })
}
