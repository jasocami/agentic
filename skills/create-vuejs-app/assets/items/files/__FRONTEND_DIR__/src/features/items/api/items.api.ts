import { resource } from '@/core/api/resource'
import type { NamedItem, NameValues } from '@/shared/types/list.types'

export const itemsApi = resource<NamedItem, NameValues>('/items')
