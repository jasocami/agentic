<template>
  <v-container fluid>
    <h1 class="text-headline-large mb-6">Items</h1>
    <v-alert v-if="loadError" type="error" variant="tonal" :text="loadError">
      <template #append>
        <v-btn @click="load">Retry</v-btn>
      </template>
    </v-alert>
    <ItemsCard v-else v-model="items" :loading="loading" />
  </v-container>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { errorMessage } from '@/core/api/errors'
import { itemsApi } from '@/features/items/api/items.api'
import ItemsCard from '@/features/items/components/ItemsCard.vue'
import type { NamedItem } from '@/shared/types/list.types'

const items = ref<NamedItem[]>([])
const loading = ref(false)
const loadError = ref('')

onMounted(load)

async function load(): Promise<void> {
  loading.value = true
  loadError.value = ''
  try {
    items.value = await itemsApi.list()
  } catch (error) {
    loadError.value = errorMessage(error)
  } finally {
    loading.value = false
  }
}
</script>
