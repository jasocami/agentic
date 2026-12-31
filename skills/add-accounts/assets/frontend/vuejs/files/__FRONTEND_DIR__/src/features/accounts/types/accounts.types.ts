export interface UserRead {
  id: number
  first_name: string | null
  last_name: string | null
  email: string
  is_active: boolean
  is_staff: boolean
  role: string | null
  created_at: string
  last_login: string | null
}

// The body that changes the signed-in user's names.
export interface ProfileNames {
  first_name: string | null
  last_name: string | null
}

// The body staff send to create a user.
export interface UserCreate {
  first_name: string | null
  last_name: string | null
  email: string
  password: string
  repeat_password: string
  is_active: boolean
  is_staff: boolean
}

// The body staff send to change a user. The API leaves out fields that are not sent.
export type UserUpdate = Partial<Pick<UserRead, 'first_name' | 'last_name' | 'email' | 'is_active' | 'is_staff'>>
