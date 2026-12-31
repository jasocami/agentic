interface SessionHandlers {
  getAccessToken: () => string | null
  refresh: () => Promise<boolean>
  onExpired: () => void
}

let handlers: SessionHandlers | null = null
let pendingRefresh: Promise<boolean> | null = null

export function configureSession(next: SessionHandlers): void {
  handlers = next
}

export function getAccessToken(): string | null {
  return handlers?.getAccessToken() ?? null
}

// Parallel 401s share one refresh call. A refresh token is single-use, so a second call would fail.
export function refreshAccessToken(): Promise<boolean> {
  if (!handlers) {
    return Promise.resolve(false)
  }
  pendingRefresh ??= handlers.refresh().finally(() => {
    pendingRefresh = null
  })
  return pendingRefresh
}

export function notifySessionExpired(): void {
  handlers?.onExpired()
}
