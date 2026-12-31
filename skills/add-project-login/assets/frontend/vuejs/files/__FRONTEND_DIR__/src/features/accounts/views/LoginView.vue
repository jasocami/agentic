<template>
  <AuthCard title="Login">
    <template #content>
      <v-alert
        v-if="route.query.registered"
        type="success"
        variant="tonal"
        class="mb-4"
        text="Account created. Sign in to continue."
      />
      <v-alert v-if="error" v-model="hasError" type="error" variant="tonal" closable class="mb-4" :text="error" />
      <v-form id="login-form" @submit.prevent="handleSubmit">
        <v-text-field
          v-model="email"
          label="Email"
          type="email"
          autocomplete="email"
          prepend-inner-icon="mdi-email-outline"
          required
          class="mb-2"
        />
        <v-password-input v-model="password" label="Password" autocomplete="current-password" required class="mb-4" />
      </v-form>
    </template>
    <template #actions>
      <v-btn type="submit" form="login-form" variant="outlined" block :loading="loading">Sign in</v-btn>
      <v-btn :to="{ name: 'register' }" variant="text" block>Create an account</v-btn>
    </template>
  </AuthCard>
</template>

<script setup lang="ts">
import { ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { errorMessage } from '@/core/api/errors'
import AuthCard from '@/features/accounts/components/AuthCard.vue'
import { useAuthStore } from '@/features/accounts/stores/auth.store'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()

const email = ref('')
const password = ref('')
const loading = ref(false)
const error = ref<string | null>(null)
const hasError = ref(true)

watch(error, () => {
  hasError.value = true
})

async function handleSubmit(): Promise<void> {
  error.value = null
  loading.value = true
  try {
    await authStore.login({ email: email.value, password: password.value })
    await router.push({ name: 'dashboard' })
  } catch (err) {
    error.value = errorMessage(err, 'Unable to sign in.')
  } finally {
    loading.value = false
  }
}
</script>
