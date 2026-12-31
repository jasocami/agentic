<template>
  <AuthCard title="Create an account">
    <template #content>
      <v-alert v-if="error" type="error" variant="tonal" class="mb-4" :text="error" />
      <v-form id="register-form" @submit.prevent="handleSubmit">
        <v-text-field
          v-model="firstName"
          label="First name"
          autocomplete="given-name"
          maxlength="64"
          :rules="firstNameRules"
          class="mb-2"
        />
        <v-text-field
          v-model="lastName"
          label="Last name"
          autocomplete="family-name"
          maxlength="64"
          :rules="lastNameRules"
          class="mb-2"
        />
        <v-text-field
          v-model="email"
          label="Email"
          type="email"
          autocomplete="email"
          prepend-inner-icon="mdi-email-outline"
          :rules="emailRules"
          class="mb-2"
        />
        <v-password-input
          v-model="password"
          label="Password"
          autocomplete="new-password"
          :rules="newPasswordRules"
          class="mb-2"
        />
        <v-password-input
          v-model="repeatPassword"
          label="Repeat password"
          autocomplete="new-password"
          :rules="repeatRules"
          class="mb-4"
        />
      </v-form>
    </template>
    <template #actions>
      <v-btn type="submit" form="register-form" variant="outlined" block :loading="loading">Register</v-btn>
      <v-btn :to="{ name: 'login' }" variant="text" block>Back to login</v-btn>
    </template>
  </AuthCard>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import type { SubmitEventPromise } from 'vuetify'
import { errorMessage } from '@/core/api/errors'
import { authApi } from '@/features/accounts/api/auth.api'
import AuthCard from '@/features/accounts/components/AuthCard.vue'
import { newPasswordRules, repeatPasswordRules } from '@/features/accounts/utils/passwordRules'

const router = useRouter()

const firstName = ref('')
const lastName = ref('')
const email = ref('')
const password = ref('')
const repeatPassword = ref('')
const loading = ref(false)
const error = ref('')

const firstNameRules = [(value: string) => !!value.trim() || 'First name is required.']
const lastNameRules = [(value: string) => !!value.trim() || 'Last name is required.']
const emailRules = [(value: string) => !!value.trim() || 'Email is required.']
const repeatRules = repeatPasswordRules(() => password.value)

async function handleSubmit(event: SubmitEventPromise): Promise<void> {
  const { valid } = await event
  if (!valid || loading.value) return

  error.value = ''
  loading.value = true
  try {
    await authApi.register({
      first_name: firstName.value.trim(),
      last_name: lastName.value.trim(),
      email: email.value.trim(),
      password: password.value,
      repeat_password: repeatPassword.value,
    })
    await router.push({ name: 'login', query: { registered: 'true' } })
  } catch (failure) {
    error.value = errorMessage(failure, 'Unable to register.')
  } finally {
    loading.value = false
  }
}
</script>
