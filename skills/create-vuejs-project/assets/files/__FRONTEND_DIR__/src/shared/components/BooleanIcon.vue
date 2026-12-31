<template>
  <v-icon
    :icon="value ? 'mdi-check-circle-outline' : 'mdi-close'"
    :color="value ? 'success' : 'error'"
    :aria-label="value ? 'Yes' : 'No'"
    aria-hidden="false"
    role="img"
  />
</template>

<script setup lang="ts">
defineProps<{ value: boolean }>()
</script>
