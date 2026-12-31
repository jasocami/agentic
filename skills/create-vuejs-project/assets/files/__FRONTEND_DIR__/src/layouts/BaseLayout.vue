<template>
  <!-- The app bar comes first, so Vuetify's layout places the drawer below it. -->
  <AppBar @toggle-drawer="drawer = !drawer" />
  <NavigationDrawer v-model="drawer" />
  <v-main>
    <router-view />
  </v-main>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import AppBar from '@/layouts/components/AppBar.vue'
import NavigationDrawer from '@/layouts/components/NavigationDrawer.vue'

// null lets Vuetify decide: open on desktop, closed on mobile
const drawer = ref<boolean | null>(null)
</script>
