<template>
  <BaseCard>
    <template #title>Password</template>
    <template #content>
      <v-form v-if="editing" @submit.prevent="save">
        <v-password-input
          v-model="currentPassword"
          label="Current password"
          autocomplete="current-password"
          :rules="currentRules"
          autofocus
        />
        <v-password-input
          v-model="newPassword"
          label="New password"
          autocomplete="new-password"
          :rules="newPasswordRules"
        />
        <v-password-input
          v-model="repeatPassword"
          label="Repeat new password"
          autocomplete="new-password"
          :rules="repeatRules"
        />
        <v-alert v-if="error" class="mb-4" type="error" variant="tonal" :text="error" />
        <!-- On phones the buttons stack, with Save first. -->
        <div class="d-flex flex-column-reverse flex-sm-row justify-end ga-2 mt-4">
          <v-btn color="error" :block="xs" :disabled="busy" @click="editing = false">Cancel</v-btn>
          <v-btn type="submit" :block="xs" :loading="busy">Save</v-btn>
        </div>
      </v-form>
      <template v-else>
        <v-alert v-if="changed" type="success" variant="tonal" class="mb-4" text="Password changed." />
        <div class="d-flex justify-end">
          <v-btn prepend-icon="mdi-key-outline" :block="xs" @click="edit">Change password</v-btn>
        </div>
      </template>
    </template>
  </BaseCard>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useDisplay, type SubmitEventPromise } from 'vuetify'
import { errorMessage } from '@/core/api/errors'
import { useAuthStore } from '@/features/accounts/stores/auth.store'
import { newPasswordRules, repeatPasswordRules } from '@/features/accounts/utils/passwordRules'
import BaseCard from '@/shared/components/BaseCard.vue'

const authStore = useAuthStore()
const { xs } = useDisplay()

const editing = ref(false)
const changed = ref(false)
const currentPassword = ref('')
const newPassword = ref('')
const repeatPassword = ref('')
const busy = ref(false)
const error = ref('')

const currentRules = [(value: string) => !!value || 'Current password is required.']
const repeatRules = repeatPasswordRules(() => newPassword.value)

function edit(): void {
  currentPassword.value = ''
  newPassword.value = ''
  repeatPassword.value = ''
  error.value = ''
  changed.value = false
  editing.value = true
}

// The form closes only when the request succeeds.
async function save(event: SubmitEventPromise): Promise<void> {
  const { valid } = await event
  if (!valid || busy.value) return

  busy.value = true
  error.value = ''
  try {
    await authStore.changePassword({ current_password: currentPassword.value, new_password: newPassword.value })
    editing.value = false
    changed.value = true
  } catch (failure) {
    error.value = errorMessage(failure)
  } finally {
    busy.value = false
  }
}
</script>
