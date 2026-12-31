<template>
  <v-main>
    <v-container class="fill-height" fluid>
      <v-row align="center" justify="center">
        <v-col cols="12" sm="8" md="6">
          <BaseCard>
            <template #content>
              <v-card-title class="pa-3 mt-4 text-center text-title-large text-primary">{{ title }}</v-card-title>
              <slot name="content" />
            </template>
            <template #actions>
              <div class="d-flex flex-column ga-2 w-100">
                <slot name="actions" />
              </div>
            </template>
          </BaseCard>
        </v-col>
      </v-row>
    </v-container>
  </v-main>
</template>

<script setup lang="ts">
import BaseCard from '@/shared/components/BaseCard.vue'

// The centered card of the pages that are open to signed-out users.
defineProps<{ title: string }>()
</script>
