<template>
  <BaseDialog v-model="open" :persistent="loading">
    <template #title>Delete {{ noun }}?</template>
    <template #content>
      "{{ name }}" will be removed. This can't be undone.
      <v-alert v-if="error" class="mt-4" type="error" variant="tonal" :text="error" />
    </template>
    <template #actions>
      <v-btn color="error" :disabled="loading" @click="open = false">Cancel</v-btn>
      <v-btn :loading="loading" @click="emit('confirm')">Delete</v-btn>
    </template>
  </BaseDialog>
</template>

<script setup lang="ts">
import BaseDialog from '@/shared/components/BaseDialog.vue'

defineProps<{ noun: string; name?: string; loading?: boolean; error?: string }>()
const open = defineModel<boolean>({ required: true })
const emit = defineEmits<{ confirm: [] }>()
</script>
