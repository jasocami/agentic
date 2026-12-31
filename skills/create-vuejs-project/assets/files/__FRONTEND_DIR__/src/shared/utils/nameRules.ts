// The same limits as the API: 1 to 32 characters without the outer spaces, and no repeated name.
export function nameRules(isTaken: (name: string) => boolean) {
  return [
    (value: string) => !!value.trim() || 'Name is required.',
    (value: string) => value.trim().length <= 32 || 'Name can have 32 characters at most.',
    (value: string) => !isTaken(value.trim()) || 'This name already exists.',
  ]
}

// Names that differ only in capitals are the same name, as in the database.
export function sameName(first: string, second: string): boolean {
  return first.toLowerCase() === second.toLowerCase()
}
