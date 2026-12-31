<template>
  <v-container fluid>
    <h1 class="text-headline-large mb-6">Users</h1>
    <v-alert v-if="loadError" type="error" variant="tonal" :text="loadError">
      <template #append>
        <v-btn @click="load">Retry</v-btn>
      </template>
    </v-alert>
    <BaseCard v-else>
      <template #content>
        <div class="d-flex flex-wrap align-center justify-space-between ga-4 mb-4">
          <v-text-field
            v-model="search"
            label="Search"
            prepend-inner-icon="mdi-magnify"
            min-width="200"
            hide-details
            clearable
          />
          <v-btn prepend-icon="mdi-plus" :disabled="loading" @click="openForm(null)">Add</v-btn>
        </div>
        <v-data-table
          :headers="headers"
          :items="users"
          :loading="loading"
          :search="search ?? ''"
          :items-per-page="20"
          :items-per-page-options="[20, 50, 100, 200]"
          mobile-breakpoint="md"
        >
          <template #[`item.is_active`]="{ item }"><BooleanIcon :value="item.is_active" /></template>
          <template #[`item.is_staff`]="{ item }"><BooleanIcon :value="item.is_staff" /></template>
          <template #[`item.actions`]="{ item }">
            <RowActions
              noun="user"
              :name="item.email"
              :delete-blocked-reason="isSelf(item) ? 'You cannot delete your own account.' : undefined"
              @edit="openForm(item)"
              @delete="askDelete(item)"
            />
          </template>
        </v-data-table>
      </template>
    </BaseCard>

    <UserFormDialog v-model="formOpen" :user="editing" :is-self="!!editing && isSelf(editing)" @saved="store" />

    <ConfirmDeleteDialog
      v-model="deleteOpen"
      noun="user"
      :name="target?.email"
      :loading="deleting"
      :error="deleteError"
      @confirm="confirmDelete"
    />
  </v-container>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { errorMessage } from '@/core/api/errors'
import { usersApi } from '@/features/accounts/api/users.api'
import UserFormDialog from '@/features/accounts/components/UserFormDialog.vue'
import { useAuthStore } from '@/features/accounts/stores/auth.store'
import type { UserRead } from '@/features/accounts/types/accounts.types'
import BaseCard from '@/shared/components/BaseCard.vue'
import BooleanIcon from '@/shared/components/BooleanIcon.vue'
import ConfirmDeleteDialog from '@/shared/components/ConfirmDeleteDialog.vue'
import RowActions from '@/shared/components/RowActions.vue'

const headers = [
  { title: 'ID', key: 'id' },
  { title: 'First name', key: 'first_name' },
  { title: 'Last name', key: 'last_name' },
  { title: 'Email', key: 'email' },
  { title: 'Active?', key: 'is_active' },
  { title: 'Staff?', key: 'is_staff' },
  { title: 'Actions', key: 'actions', align: 'end', nowrap: true, sortable: false },
] as const

const auth = useAuthStore()

const users = ref<UserRead[]>([])
const search = ref<string | null>('')
const loading = ref(false)
const loadError = ref('')
const formOpen = ref(false)
const editing = ref<UserRead | null>(null)
const deleteOpen = ref(false)
const target = ref<UserRead | null>(null)
const deleting = ref(false)
const deleteError = ref('')

onMounted(load)

async function load(): Promise<void> {
  loading.value = true
  loadError.value = ''
  try {
    users.value = await usersApi.list()
  } catch (error) {
    loadError.value = errorMessage(error)
  } finally {
    loading.value = false
  }
}

function isSelf(user: UserRead): boolean {
  return user.id === auth.user?.id
}

function openForm(user: UserRead | null): void {
  editing.value = user
  formOpen.value = true
}

function store(saved: UserRead): void {
  const exists = users.value.some((user) => user.id === saved.id)
  users.value = exists ? users.value.map((user) => (user.id === saved.id ? saved : user)) : [...users.value, saved]
  // The signed-in user's own edit also changes what the rest of the app shows.
  if (isSelf(saved)) auth.user = saved
}

function askDelete(user: UserRead): void {
  deleteError.value = ''
  target.value = user
  deleteOpen.value = true
}

async function confirmDelete(): Promise<void> {
  const id = target.value?.id
  if (id === undefined || deleting.value) return

  deleting.value = true
  deleteError.value = ''
  try {
    await usersApi.remove(id)
    users.value = users.value.filter((user) => user.id !== id)
    deleteOpen.value = false
  } catch (failure) {
    deleteError.value = errorMessage(failure)
  } finally {
    deleting.value = false
  }
}
</script>
