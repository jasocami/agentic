import { del, get, patch, post } from '@/core/api/client'

/** The list, create, update and delete calls of one API path. */
export function resource<Item, Values>(path: string) {
  return {
    list: (): Promise<Item[]> => get<Item[]>(path),
    create: (values: Values): Promise<Item> => post<Item>(path, values),
    update: (id: number, values: Values): Promise<Item> => patch<Item>(`${path}/${id}`, values),
    remove: (id: number): Promise<void> => del<void>(`${path}/${id}`),
  }
}
