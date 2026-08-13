<template>
  <nav class="bg-white shadow-sm">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex justify-between h-16">
        <div class="flex items-center space-x-8">
          <h1 class="text-2xl font-bold text-blue-600">EduRAG</h1>
          <div class="hidden md:flex space-x-4">
            <router-link
              v-for="link in links"
              :key="link.to"
              :to="link.to"
              class="px-3 py-2 text-sm font-medium hover:text-blue-600"
              :class="isActive(link.to) ? 'text-gray-900' : 'text-gray-700'"
            >
              {{ link.label }}
            </router-link>
          </div>
        </div>
        <div class="flex items-center space-x-4">
          <span class="text-sm text-gray-700">{{ auth.user?.email }}</span>
          <button @click="handleLogout" class="text-sm font-medium text-gray-500 hover:text-red-600">
            Cerrar sesión
          </button>
        </div>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()

const links = [
  { to: '/dashboard', label: 'Dashboard' },
  { to: '/courses', label: 'Cursos' },
  { to: '/enrollments', label: 'Inscripciones' },
  { to: '/chat', label: 'Chat RAG' },
  { to: '/analytics', label: 'Analíticas' },
  { to: '/admin', label: 'Administración' },
]

const isActive = (to) => route.path.startsWith(to)

const handleLogout = () => {
  auth.logout()
  router.push('/login')
}
</script>
