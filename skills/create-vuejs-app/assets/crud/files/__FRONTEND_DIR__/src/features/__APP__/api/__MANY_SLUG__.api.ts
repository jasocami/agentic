import { resource } from '@/core/api/resource'
import type { NamedItem, NameValues } from '@/shared/types/list.types'

export const __MANY_CAMEL__Api = resource<NamedItem, NameValues>('/__APP_SLUG__/__MANY_SLUG__')
