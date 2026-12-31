import { env } from '@/core/config/env'
import { ApiError, type ErrorPayload } from '@/core/api/errors'
import { getAccessToken, notifySessionExpired, refreshAccessToken } from '@/core/api/session'

type Method = 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE'

export interface RequestOptions {
  /** Send no Authorization header. For login. */
  skipAuth?: boolean
  /** On a 401, do not try to renew the tokens. For the refresh and logout calls themselves. */
  skipRefresh?: boolean
  signal?: AbortSignal
}

async function toApiError(response: Response): Promise<ApiError> {
  let payload: ErrorPayload = {
    code: `http_${response.status}`,
    message: response.statusText || 'Request failed.',
  }
  try {
    const data = (await response.json()) as Partial<ErrorPayload>
    if (typeof data.code === 'string' && typeof data.message === 'string') {
      payload = { code: data.code, message: data.message }
    }
  } catch {
    // Not a JSON error body: keep the fallback.
  }
  return new ApiError(response.status, payload)
}

async function request<T>(
  method: Method,
  path: string,
  body: unknown,
  options: RequestOptions,
  retried = false,
): Promise<T> {
  const headers = new Headers()
  if (body !== undefined) {
    headers.set('Content-Type', 'application/json')
  }
  const token = options.skipAuth ? null : getAccessToken()
  if (token) {
    headers.set('Authorization', `Bearer ${token}`)
  }

  const response = await fetch(`${env.apiBaseUrl}${path}`, {
    method,
    headers,
    body: body === undefined ? undefined : JSON.stringify(body),
    signal: options.signal,
  })

  if (response.status === 401 && !options.skipAuth && !options.skipRefresh && !retried) {
    if (await refreshAccessToken()) {
      return request<T>(method, path, body, options, true)
    }
    notifySessionExpired()
  }

  if (!response.ok) {
    throw await toApiError(response)
  }
  if (response.status === 204) {
    return undefined as T
  }
  return (await response.json()) as T
}

export function get<T>(path: string, options: RequestOptions = {}): Promise<T> {
  return request<T>('GET', path, undefined, options)
}

export function post<T>(path: string, body?: unknown, options: RequestOptions = {}): Promise<T> {
  return request<T>('POST', path, body, options)
}

export function put<T>(path: string, body?: unknown, options: RequestOptions = {}): Promise<T> {
  return request<T>('PUT', path, body, options)
}

export function patch<T>(path: string, body?: unknown, options: RequestOptions = {}): Promise<T> {
  return request<T>('PATCH', path, body, options)
}

// `delete` is a reserved word, so the export is `del`.
export function del<T>(path: string, options: RequestOptions = {}): Promise<T> {
  return request<T>('DELETE', path, undefined, options)
}
