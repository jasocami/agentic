export const env = {
  // VITE_API_BASE_URL is the address of the server. Every endpoint is under /api.
  apiBaseUrl: `${import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000'}/api`,
} as const
