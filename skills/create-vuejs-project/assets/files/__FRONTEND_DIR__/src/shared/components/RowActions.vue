<template>
  <v-btn
    icon="mdi-pencil"
    class="mr-3"
    color="accent"
    variant="text"
    size="small"
    :aria-label="`Edit ${noun} ${name}`"
    @click="emit('edit')"
  />
  <!-- A disabled button gets no events, so the wrapper holds the tooltip. -->
  <span class="d-inline-block" :tabindex="deleteBlockedReason ? 0 : undefined">
    <v-btn
      icon="mdi-delete"
      color="error"
      variant="text"
      size="small"
      :disabled="!!deleteBlockedReason"
      :aria-label="`Delete ${noun} ${name}`"
      @click="emit('delete')"
    />
    <v-tooltip activator="parent" location="top" :disabled="!deleteBlockedReason">
      {{ deleteBlockedReason }}
    </v-tooltip>
  </span>
</template>

<script setup lang="ts">
// The buttons of a table row. With `deleteBlockedReason`, delete is disabled and the tooltip says why.
defineProps<{ noun: string; name: string; deleteBlockedReason?: string }>()
const emit = defineEmits<{ edit: []; delete: [] }>()
</script>
