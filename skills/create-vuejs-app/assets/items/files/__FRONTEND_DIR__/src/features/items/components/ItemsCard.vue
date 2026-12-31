<template>
  <BaseCard>
    <template #title>Items</template>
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
        :items="items"
        :loading="loading"
        :search="search ?? ''"
        :filter-keys="['name']"
        :sort-by="[{ key: 'name', order: 'asc' }]"
        :items-per-page="-1"
        :mobile-breakpoint="0"
        hide-default-footer
      >
        <template #[`item.actions`]="{ item }">
          <RowActions noun="item" :name="item.name" @edit="openForm(item)" @delete="askDelete(item)" />
        </template>
      </v-data-table>
    </template>
  </BaseCard>

  <BaseDialog v-model="formOpen" :persistent="busy">
    <template #title>{{ editing ? 'Edit' : 'Add' }} item</template>
    <template #content>
      <!-- The buttons sit outside the form, so Save names it with the `form` attribute. -->
      <v-form :id="formId" @submit.prevent="submit">
        <v-text-field v-model="name" label="Name" :rules="rules" counter="32" autofocus />
      </v-form>
      <v-alert v-if="error" class="mt-4" type="error" variant="tonal" :text="error" />
    </template>
    <template #actions>
      <v-btn color="error" :disabled="busy" @click="formOpen = false">Cancel</v-btn>
      <v-btn type="submit" :form="formId" :loading="busy">Save</v-btn>
    </template>
  </BaseDialog>

  <ConfirmDeleteDialog
    v-model="deleteOpen"
    noun="item"
    :name="target?.name"
    :loading="busy"
    :error="error"
    @confirm="confirmDelete"
  />
</template>

<script setup lang="ts">
import { ref, useId } from 'vue'
import type { SubmitEventPromise } from 'vuetify'
import { errorMessage } from '@/core/api/errors'
import { itemsApi } from '@/features/items/api/items.api'
import BaseCard from '@/shared/components/BaseCard.vue'
import BaseDialog from '@/shared/components/BaseDialog.vue'
import ConfirmDeleteDialog from '@/shared/components/ConfirmDeleteDialog.vue'
import RowActions from '@/shared/components/RowActions.vue'
import type { NamedItem, NameValues } from '@/shared/types/list.types'
import { nameRules, sameName } from '@/shared/utils/nameRules'

defineProps<{ loading?: boolean }>()

const items = defineModel<NamedItem[]>({ required: true })

const headers = [
  { title: 'Name', key: 'name' },
  { title: 'Actions', key: 'actions', align: 'end', nowrap: true, sortable: false },
] as const

const formId = useId()
const search = ref<string | null>('')
const formOpen = ref(false)
const editing = ref<NamedItem | null>(null)
const name = ref('')
const deleteOpen = ref(false)
const target = ref<NamedItem | null>(null)
const busy = ref(false) // a request is running
const error = ref('') // its message, shown in the open dialog

const rules = nameRules((value) =>
  items.value.some((item) => sameName(item.name, value) && item.id !== editing.value?.id),
)

function openForm(item: NamedItem | null): void {
  error.value = ''
  editing.value = item
  name.value = item?.name ?? ''
  formOpen.value = true
}

function askDelete(item: NamedItem): void {
  error.value = ''
  target.value = item
  deleteOpen.value = true
}

async function createItem(values: NameValues): Promise<void> {
  const created = await itemsApi.create(values)
  items.value = [...items.value, created]
}

async function updateItem(id: number, values: NameValues): Promise<void> {
  const updated = await itemsApi.update(id, values)
  items.value = items.value.map((item) => (item.id === id ? updated : item))
}

async function deleteItem(id: number): Promise<void> {
  await itemsApi.remove(id)
  items.value = items.value.filter((item) => item.id !== id)
}

// Runs a request and closes its dialog only when it succeeds.
async function run(request: () => Promise<void>, close: () => void): Promise<void> {
  if (busy.value) return
  busy.value = true
  error.value = ''
  try {
    await request()
    close()
  } catch (failure) {
    error.value = errorMessage(failure)
  } finally {
    busy.value = false
  }
}

async function submit(event: SubmitEventPromise): Promise<void> {
  const { valid } = await event
  if (!valid) return

  const id = editing.value?.id
  const values = { name: name.value.trim() }
  await run(
    () => (id === undefined ? createItem(values) : updateItem(id, values)),
    () => (formOpen.value = false),
  )
}

async function confirmDelete(): Promise<void> {
  const id = target.value?.id
  if (id === undefined) return

  await run(
    () => deleteItem(id),
    () => (deleteOpen.value = false),
  )
}
</script>
