// The same limits as the API.
export const newPasswordRules = [
  (value: string) => value.length >= 6 || 'Password needs at least 6 characters.',
  (value: string) => value.length <= 128 || 'Password can have 128 characters at most.',
]

export function repeatPasswordRules(password: () => string) {
  return [(value: string) => value === password() || 'Passwords do not match.']
}
