<template>
  <v-container fluid>
    <h1 class="text-headline-large mb-6">__MANY_TITLE__</h1>
    <v-alert v-if="loadError" type="error" variant="tonal" :text="loadError">
      <template #append>
        <v-btn @click="load">Retry</v-btn>
      </template>
    </v-alert>
    <__MANY_PASCAL__Card v-else v-model="rows" :loading="loading" />
  </v-container>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { errorMessage } from '@/core/api/errors'
import { __MANY_CAMEL__Api } from '@/features/__APP__/api/__MANY_SLUG__.api'
import __MANY_PASCAL__Card from '@/features/__APP__/components/__MANY_PASCAL__Card.vue'
import type { NamedItem } from '@/shared/types/list.types'

const rows = ref<NamedItem[]>([])
const loading = ref(false)
const loadError = ref('')

onMounted(load)

async function load(): Promise<void> {
  loading.value = true
  loadError.value = ''
  try {
    rows.value = await __MANY_CAMEL__Api.list()
  } catch (error) {
    loadError.value = errorMessage(error)
  } finally {
    loading.value = false
  }
}
</script>
