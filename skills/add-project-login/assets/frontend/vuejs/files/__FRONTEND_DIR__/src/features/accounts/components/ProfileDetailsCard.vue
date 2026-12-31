<template>
  <BaseCard>
    <template #title>Account details</template>
    <template #content>
      <v-form v-if="editing" @submit.prevent="save">
        <v-row>
          <v-col cols="12" sm="6">
            <v-text-field v-model="firstName" label="First name" maxlength="64" counter autofocus />
          </v-col>
          <v-col cols="12" sm="6">
            <v-text-field v-model="lastName" label="Last name" maxlength="64" counter />
          </v-col>
        </v-row>
        <v-alert v-if="error" class="mb-4" type="error" variant="tonal" :text="error" />
        <!-- On phones the buttons stack, with Save first. -->
        <div class="d-flex flex-column-reverse flex-sm-row justify-end ga-2 mt-4">
          <v-btn color="error" :block="xs" :disabled="busy" @click="editing = false">Cancel</v-btn>
          <v-btn type="submit" :block="xs" :loading="busy">Save</v-btn>
        </div>
      </v-form>
      <template v-else>
        <v-row>
          <v-col v-for="detail in details" :key="detail.label" cols="12" sm="6">
            <div class="text-body-small text-medium-emphasis">{{ detail.label }}</div>
            <div class="text-body-large text-break">{{ detail.value }}</div>
          </v-col>
        </v-row>
        <div class="d-flex justify-end mt-4">
          <v-btn prepend-icon="mdi-pencil" :block="xs" @click="edit">Edit name</v-btn>
        </div>
      </template>
    </template>
  </BaseCard>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue'
import { useDisplay } from 'vuetify'
import { errorMessage } from '@/core/api/errors'
import { accountsApi } from '@/features/accounts/api/accounts.api'
import type { UserRead } from '@/features/accounts/types/accounts.types'
import BaseCard from '@/shared/components/BaseCard.vue'

const user = defineModel<UserRead>({ required: true })

const { xs } = useDisplay()

const editing = ref(false)
const firstName = ref('')
const lastName = ref('')
const busy = ref(false)
const error = ref('')

const details = computed(() => [
  { label: 'First name', value: user.value.first_name ?? 'Not set' },
  { label: 'Last name', value: user.value.last_name ?? 'Not set' },
  { label: 'Joined', value: formatDate(user.value.created_at) },
  { label: 'Last login', value: formatLastLogin(user.value.last_login) },
])

function formatDate(value: string): string {
  return value.slice(0, 10)
}

// The API sends UTC with no time zone.
function formatLastLogin(value: string | null): string {
  return value ? `${value.replace('T', ' ').slice(0, 16)} UTC` : 'Never'
}

function edit(): void {
  firstName.value = user.value.first_name ?? ''
  lastName.value = user.value.last_name ?? ''
  error.value = ''
  editing.value = true
}

// The form closes only when the request succeeds.
async function save(): Promise<void> {
  if (busy.value) return
  busy.value = true
  error.value = ''
  try {
    user.value = await accountsApi.updateMe({
      first_name: firstName.value.trim() || null,
      last_name: lastName.value.trim() || null,
    })
    editing.value = false
  } catch (failure) {
    error.value = errorMessage(failure)
  } finally {
    busy.value = false
  }
}
</script>
