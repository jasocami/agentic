<template>
  <BaseCard>
    <template #title>__MANY_TITLE__</template>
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
        :items="rows"
        :loading="loading"
        :search="search ?? ''"
        :filter-keys="['name']"
        :sort-by="[{ key: 'name', order: 'asc' }]"
        :items-per-page="-1"
        :mobile-breakpoint="0"
        hide-default-footer
      >
        <template #[`item.actions`]="{ item }">
          <RowActions noun="__ONE_LABEL__" :name="item.name" @edit="openForm(item)" @delete="askDelete(item)" />
        </template>
      </v-data-table>
    </template>
  </BaseCard>

  <BaseDialog v-model="formOpen" :persistent="busy">
    <template #title>{{ editing ? 'Edit' : 'Add' }} __ONE_LABEL__</template>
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
    noun="__ONE_LABEL__"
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
import { __MANY_CAMEL__Api } from '@/features/__APP__/api/__MANY_SLUG__.api'
import BaseCard from '@/shared/components/BaseCard.vue'
import BaseDialog from '@/shared/components/BaseDialog.vue'
import ConfirmDeleteDialog from '@/shared/components/ConfirmDeleteDialog.vue'
import RowActions from '@/shared/components/RowActions.vue'
import type { NamedItem, NameValues } from '@/shared/types/list.types'
import { nameRules, sameName } from '@/shared/utils/nameRules'

defineProps<{ loading?: boolean }>()

const rows = defineModel<NamedItem[]>({ required: true })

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
  rows.value.some((item) => sameName(item.name, value) && item.id !== editing.value?.id),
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

async function createRow(values: NameValues): Promise<void> {
  const created = await __MANY_CAMEL__Api.create(values)
  rows.value = [...rows.value, created]
}

async function updateRow(id: number, values: NameValues): Promise<void> {
  const updated = await __MANY_CAMEL__Api.update(id, values)
  rows.value = rows.value.map((item) => (item.id === id ? updated : item))
}

async function deleteRow(id: number): Promise<void> {
  await __MANY_CAMEL__Api.remove(id)
  rows.value = rows.value.filter((item) => item.id !== id)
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
    () => (id === undefined ? createRow(values) : updateRow(id, values)),
    () => (formOpen.value = false),
  )
}

async function confirmDelete(): Promise<void> {
  const id = target.value?.id
  if (id === undefined) return

  await run(
    () => deleteRow(id),
    () => (deleteOpen.value = false),
  )
}
</script>
