<template>
  <BaseDialog v-model="open" :persistent="busy">
    <template #title>{{ user ? 'Edit' : 'Add' }} user</template>
    <template #content>
      <!-- The buttons sit outside the form, so Save names it with the `form` attribute. -->
      <v-form :id="formId" @submit.prevent="submit">
        <v-text-field v-model="firstName" label="First name" maxlength="64" autofocus />
        <v-text-field v-model="lastName" label="Last name" maxlength="64" />
        <v-text-field v-model="email" label="Email" type="email" :rules="emailRules" />
        <template v-if="!user">
          <v-password-input v-model="password" label="Password" autocomplete="new-password" :rules="newPasswordRules" />
          <v-password-input
            v-model="repeatPassword"
            label="Repeat password"
            autocomplete="new-password"
            :rules="repeatRules"
          />
        </template>
        <!-- Nobody can change their own status. -->
        <v-switch v-model="isActive" label="Active" color="primary" :disabled="isSelf" hide-details />
        <v-switch v-model="isStaff" label="Staff" color="primary" :disabled="isSelf" hide-details />
      </v-form>
      <v-alert v-if="error" class="mt-4" type="error" variant="tonal" :text="error" />
    </template>
    <template #actions>
      <v-btn color="error" :disabled="busy" @click="open = false">Cancel</v-btn>
      <v-btn type="submit" :form="formId" :loading="busy">Save</v-btn>
    </template>
  </BaseDialog>
</template>

<script setup lang="ts">
import { ref, useId, watch } from 'vue'
import type { SubmitEventPromise } from 'vuetify'
import { errorMessage } from '@/core/api/errors'
import { usersApi } from '@/features/accounts/api/users.api'
import type { UserRead } from '@/features/accounts/types/accounts.types'
import { newPasswordRules, repeatPasswordRules } from '@/features/accounts/utils/passwordRules'
import BaseDialog from '@/shared/components/BaseDialog.vue'

// `user` is the one being edited, or null to create one. `isSelf` is true for the signed-in user.
const props = defineProps<{ user: UserRead | null; isSelf?: boolean }>()
const open = defineModel<boolean>({ required: true })
const emit = defineEmits<{ saved: [user: UserRead] }>()

const formId = useId()
const firstName = ref('')
const lastName = ref('')
const email = ref('')
const password = ref('')
const repeatPassword = ref('')
const isActive = ref(true)
const isStaff = ref(false)
const busy = ref(false)
const error = ref('')

const emailRules = [(value: string) => !!value.trim() || 'Email is required.']
const repeatRules = repeatPasswordRules(() => password.value)

// Every opening starts from the stored values.
watch(
  open,
  (isOpen) => {
    if (!isOpen) return
    firstName.value = props.user?.first_name ?? ''
    lastName.value = props.user?.last_name ?? ''
    email.value = props.user?.email ?? ''
    password.value = ''
    repeatPassword.value = ''
    isActive.value = props.user?.is_active ?? true
    isStaff.value = props.user?.is_staff ?? false
    error.value = ''
  },
  { immediate: true },
)

function save(): Promise<UserRead> {
  const names = {
    first_name: firstName.value.trim() || null,
    last_name: lastName.value.trim() || null,
    email: email.value.trim(),
  }
  const status = { is_active: isActive.value, is_staff: isStaff.value }
  if (props.user) {
    return usersApi.update(props.user.id, props.isSelf ? names : { ...names, ...status })
  }
  return usersApi.create({
    ...names,
    ...status,
    password: password.value,
    repeat_password: repeatPassword.value,
  })
}

async function submit(event: SubmitEventPromise): Promise<void> {
  const { valid } = await event
  if (!valid || busy.value) return

  busy.value = true
  error.value = ''
  try {
    emit('saved', await save())
    open.value = false
  } catch (failure) {
    error.value = errorMessage(failure)
  } finally {
    busy.value = false
  }
}
</script>
