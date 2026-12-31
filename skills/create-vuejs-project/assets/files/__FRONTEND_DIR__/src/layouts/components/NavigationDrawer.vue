<template>
  <v-navigation-drawer v-model="drawer">
    <v-list nav>
      <template v-for="item in items" :key="item.title">
        <v-list-group v-if="item.children" :value="item.title">
          <template #activator="{ props }">
            <v-list-item v-bind="props" :prepend-icon="item.icon" :title="item.title" />
          </template>
          <v-list-item
            v-for="child in item.children"
            :key="child.title"
            :prepend-icon="child.icon"
            :title="child.title"
            :to="{ name: child.route }"
          />
        </v-list-group>
        <v-list-item v-else :prepend-icon="item.icon" :title="item.title" :to="{ name: item.route }" exact />
      </template>
    </v-list>
  </v-navigation-drawer>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { MenuItem } from '@/layouts/types/menu.types'
// [imports]

const MENU: MenuItem[] = [
  { title: 'Dashboard', icon: 'mdi-view-dashboard', route: 'dashboard' },
  // [menu]
]

const drawer = defineModel<boolean | null>({ required: true })
// An entry is shown when every filter accepts it. A hidden group hides its children with it.
const filters: ((item: MenuItem) => boolean)[] = []
// [filters]
const items = computed(() => MENU.filter((item) => filters.every((accepts) => accepts(item))))
</script>
