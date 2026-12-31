<template>
  <v-container max-width="720">
    <h1 class="text-headline-large mb-6">Profile</h1>
    <v-alert v-if="loadError" type="error" variant="tonal" :text="loadError">
      <template #append>
        <v-btn @click="load">Retry</v-btn>
      </template>
    </v-alert>
    <v-progress-linear v-else-if="loading || !auth.user" indeterminate color="primary" />
    <div v-else class="d-flex flex-column ga-4">
      <BaseCard>
        <template #content>
          <div class="d-flex align-center ga-4">
            <v-avatar :size="xs ? 64 : 80" color="primary" variant="tonal">
              <v-icon icon="mdi-account" :size="xs ? 40 : 52" />
            </v-avatar>
            <!-- min-width lets a long email wrap instead of widening the card. -->
            <div class="min-width-0">
              <div class="d-flex flex-wrap align-center ga-2">
                <h2 class="text-title-large text-break">{{ fullName }}</h2>
                <v-chip v-if="auth.isStaff" color="primary" size="small">Staff</v-chip>
              </div>
              <div class="text-medium-emphasis text-break">{{ auth.user.email }}</div>
            </div>
          </div>
        </template>
      </BaseCard>
      <ProfileDetailsCard v-model="auth.user" />
      <ChangePasswordCard />
    </div>
  </v-container>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useDisplay } from 'vuetify'
import { errorMessage } from '@/core/api/errors'
import ChangePasswordCard from '@/features/accounts/components/ChangePasswordCard.vue'
import ProfileDetailsCard from '@/features/accounts/components/ProfileDetailsCard.vue'
import { useAuthStore } from '@/features/accounts/stores/auth.store'
import BaseCard from '@/shared/components/BaseCard.vue'

const auth = useAuthStore()
const { xs } = useDisplay()

const loading = ref(false)
const loadError = ref('')

const fullName = computed(
  () => [auth.user?.first_name, auth.user?.last_name].filter(Boolean).join(' ') || 'Unnamed user',
)
onMounted(load)

async function load(): Promise<void> {
  loading.value = true
  loadError.value = ''
  try {
    // The user is read again, so the last login and the names are current.
    await auth.fetchCurrentUser()
    // fetchCurrentUser keeps the session on a failure and leaves the user empty.
    if (!auth.user) loadError.value = errorMessage(null)
  } catch (error) {
    loadError.value = errorMessage(error)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.min-width-0 {
  min-width: 0;
}
</style>
