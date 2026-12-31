export interface MenuItem {
  title: string
  icon: string
  route?: string // entries with children have no page of their own
  staffOnly?: boolean
  children?: MenuItem[]
}
