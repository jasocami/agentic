<template>
  <v-card elevation="2">
    <template v-if="$slots.title">
      <v-card-title class="text-primary font-weight-bold pt-3 pb-5">
        <slot name="title" />
      </v-card-title>
      <v-divider v-if="divided && ($slots.content || $slots.actions)" />
    </template>
    <v-card-text v-if="$slots.content">
      <slot name="content" />
    </v-card-text>
    <v-divider v-if="divided && $slots.content && $slots.actions" />
    <v-card-actions v-if="$slots.actions" class="justify-end px-4" :class="divided ? 'py-3' : 'pb-4'">
      <slot name="actions" />
    </v-card-actions>
  </v-card>
</template>

<script setup lang="ts">
// `divided` draws a line between the sections that are filled.
defineProps<{ divided?: boolean }>()
</script>
