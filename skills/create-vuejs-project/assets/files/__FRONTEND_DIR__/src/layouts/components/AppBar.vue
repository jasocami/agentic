<template>
  <v-app-bar>
    <v-app-bar-nav-icon aria-label="Toggle navigation" @click="emit('toggle-drawer')" />
    <v-app-bar-title>
      <router-link :to="{ name: 'dashboard' }" class="text-decoration-none text-high-emphasis">__TITLE__</router-link>
    </v-app-bar-title>
    <!-- [app-bar-actions] -->
  </v-app-bar>
</template>

<script setup lang="ts">
// [imports]

const emit = defineEmits<{ 'toggle-drawer': [] }>()
// [setup]
</script>
