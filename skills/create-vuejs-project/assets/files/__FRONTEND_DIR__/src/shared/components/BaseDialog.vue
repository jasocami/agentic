<template>
  <v-dialog v-model="open" max-width="440">
    <template v-if="$slots.activator" #activator="slotProps">
      <slot name="activator" v-bind="slotProps" />
    </template>
    <BaseCard divided>
      <template v-if="$slots.title" #title>
        <slot name="title" />
      </template>
      <template v-if="$slots.content" #content>
        <slot name="content" />
      </template>
      <template v-if="$slots.actions" #actions>
        <slot name="actions" />
      </template>
    </BaseCard>
  </v-dialog>
</template>

<script setup lang="ts">
import BaseCard from '@/shared/components/BaseCard.vue'

// Attributes go to v-dialog, so `max-width` or `persistent` replace or add to what is set here.
const open = defineModel<boolean>()
</script>
