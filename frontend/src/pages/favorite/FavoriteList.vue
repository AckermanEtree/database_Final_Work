<template>
  <section class="favorite-page">
    <header class="page-header">
      <h2>我的收藏</h2>
      <button @click="loadFavorites">刷新</button>
    </header>
    <p class="hint">{{ message }}</p>
    <div class="favorite-grid">
      <article v-for="item in items" :key="item.favorite_id" class="favorite-card">
        <h3>{{ item.product_name }}</h3>
        <p class="meta">产地：{{ item.origin }}</p>
        <p class="meta">价格：￥{{ item.price ?? "-" }}</p>
        <button class="danger" @click="remove(item.favorite_id)">取消收藏</button>
      </article>
    </div>
  </section>
</template>

<script setup lang="ts">
import { onMounted, ref } from "vue";
import { fetchFavorites, deleteFavorite } from "../../services/favorite";

type FavoriteItem = {
  favorite_id: number;
  product_name: string;
  origin: string;
  price?: number;
};

const items = ref<FavoriteItem[]>([]);
const message = ref("");

const loadFavorites = async () => {
  if (!localStorage.getItem("access_token")) {
    message.value = "请先登录再查看收藏";
    items.value = [];
    return;
  }
  const { data } = await fetchFavorites();
  items.value = data.items || [];
};

const remove = async (favoriteId: number) => {
  if (!localStorage.getItem("access_token")) {
    message.value = "请先登录再操作收藏";
    return;
  }
  await deleteFavorite(favoriteId);
  await loadFavorites();
};

onMounted(loadFavorites);
</script>

<style scoped>
.favorite-page {
  display: grid;
  gap: 16px;
}

.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

button {
  padding: 8px 12px;
  border: none;
  border-radius: 6px;
  background: var(--accent-dark);
  color: #fff;
}

button.danger {
  background: var(--danger);
}

.favorite-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 16px;
}

.favorite-card {
  padding: 16px;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--card);
}

.meta {
  margin: 4px 0;
  color: var(--muted);
}

.hint {
  margin: 0;
  color: var(--accent);
}
</style>
