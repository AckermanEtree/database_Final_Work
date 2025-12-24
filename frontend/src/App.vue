<template>
  <div class="app-shell">
    <header class="app-header">
      <div class="brand">
        <span class="brand-title">特色时令特产集市</span>
        <span class="brand-subtitle">产地直供 · 时令优选</span>
      </div>
      <nav class="nav">
        <RouterLink to="/">首页</RouterLink>
        <RouterLink to="/products">商品</RouterLink>
        <RouterLink to="/products/new">发布</RouterLink>
        <RouterLink to="/products/manage">管理</RouterLink>
        <RouterLink to="/cart">购物车</RouterLink>
        <RouterLink to="/orders">订单</RouterLink>
        <RouterLink to="/favorites">收藏</RouterLink>
        <RouterLink to="/complaints">投诉</RouterLink>
        <RouterLink to="/admin">后台</RouterLink>
        <RouterLink to="/login">登录</RouterLink>
        <RouterLink to="/register">注册</RouterLink>
      </nav>
    </header>
    <main>
      <RouterView />
    </main>
  </div>
</template>

<script setup lang="ts">
import { RouterLink, RouterView } from "vue-router";
</script>

<style scoped>
.app-shell {
  min-height: 100vh;
  position: relative;
  overflow: hidden;
}

.app-shell::before {
  content: "";
  position: absolute;
  inset: -200px 0 auto 0;
  height: 380px;
  background: radial-gradient(circle at 30% 30%, rgba(255, 230, 170, 0.55), transparent 60%),
    radial-gradient(circle at 70% 20%, rgba(205, 230, 190, 0.45), transparent 55%);
  pointer-events: none;
}

.app-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  padding: 20px 24px 16px;
  border-bottom: 1px solid var(--border);
  background: rgba(255, 253, 248, 0.8);
  backdrop-filter: blur(6px);
  position: sticky;
  top: 0;
  z-index: 10;
}

.brand {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.brand-title {
  font-size: 22px;
  font-weight: 700;
  letter-spacing: 1px;
  color: var(--ink);
}

.brand-subtitle {
  font-size: 12px;
  color: var(--muted);
  letter-spacing: 2px;
  text-transform: uppercase;
}

.nav {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  font-weight: 600;
  justify-content: flex-end;
  max-width: 720px;
}

.nav a {
  padding: 6px 12px;
  border-radius: 999px;
  background: rgba(138, 90, 43, 0.08);
  border: 1px solid transparent;
  transition: all 0.2s ease;
}

.nav a.router-link-active {
  border-color: rgba(138, 90, 43, 0.6);
  background: rgba(138, 90, 43, 0.12);
}

@media (max-width: 900px) {
  .app-header {
    flex-direction: column;
    gap: 12px;
  }

  .nav {
    justify-content: flex-start;
  }
}
</style>
