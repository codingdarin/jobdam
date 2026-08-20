<!-- App.vue -->
<template>
  <div id="app" class="d-flex flex-column min-vh-100">
    <NavBar />
    <main class="flex-grow-1">
      <RouterView />
    </main>
    <Footer />
  </div>
</template>

<script setup>
import NavBar from '@/components/common/NavBar.vue'
import Footer from '@/components/common/Footer.vue'
import { RouterView } from 'vue-router'
</script>

<style>
#app {
  font-family: 'NanumSquareRound', sans-serif;
  padding-top: 70px;
}
</style>