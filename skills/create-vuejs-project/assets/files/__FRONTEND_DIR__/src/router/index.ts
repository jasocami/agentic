import { createRouter, createWebHistory } from 'vue-router'
// [imports]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    // [public-routes]
    {
      path: '/',
      component: () => import('@/layouts/BaseLayout.vue'),
      // [layout-meta]
      children: [
        { path: '', name: 'dashboard', component: () => import('@/features/dashboard/views/DashboardView.vue') },
        // [routes]
      ],
    },
  ],
})

// [guards]

export default router
