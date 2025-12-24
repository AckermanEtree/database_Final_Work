<template>
  <section class="product-page">
    <header class="page-header">
      <h2>商品列表</h2>
      <div class="filters">
        <input v-model="keyword" placeholder="搜索商品名称" />
        <button @click="loadProducts">搜索</button>
      </div>
    </header>
    <p class="hint">{{ message }}</p>
    <div class="product-grid">
      <article v-for="item in items" :key="item.product_id" class="product-card">
        <h3>{{ item.product_name }}</h3>
        <p class="meta">产地：{{ item.origin }}</p>
        <p class="meta">销售期：{{ item.sales_period || "暂无" }}</p>
        <p class="price">￥{{ item.price ?? "-" }}</p>
        <div class="actions">
          <button class="ghost" @click="favorite(item.product_id)">收藏</button>
          <button @click="addToCart(item.product_id)">加入购物车</button>
        </div>
      </article>
    </div>
  </section>
</template>

<script setup lang="ts">
import { onMounted, ref } from "vue";
import { fetchProducts } from "../../services/product";
import { addFavorite } from "../../services/favorite";
import { addToCart as addCartItem } from "../../services/cart";

type ProductItem = {
  product_id: number;
  product_name: string;
  origin: string;
  sales_period?: string;
  price?: number;
};

const items = ref<ProductItem[]>([]);
const keyword = ref("");
const message = ref("");

const loadProducts = async () => {
  const { data } = await fetchProducts({ keyword: keyword.value });
  items.value = data.items || [];
};

const favorite = async (productId: number) => {
  const token = localStorage.getItem("access_token");
  if (!token) {
    message.value = "请先登录再收藏";
    return;
  }
  try {
    await addFavorite(productId);
    message.value = "已收藏";
  } catch (error) {
    message.value = "收藏失败";
  }
};

const addToCart = async (productId: number) => {
  const token = localStorage.getItem("access_token");
  if (!token) {
    message.value = "请先登录再加入购物车";
    return;
  }
  try {
    await addCartItem({ product_id: productId, quantity: 1 });
    message.value = "已加入购物车";
  } catch (error: any) {
    message.value = error?.response?.data?.message || "加入购物车失败";
  }
};

onMounted(loadProducts);
</script>

<style scoped>
.product-page {
  display: grid;
  gap: 16px;
}

.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.filters {
  display: flex;
  gap: 8px;
}

input {
  padding: 8px 10px;
  border: 1px solid var(--border);
  border-radius: 6px;
}

button {
  padding: 8px 12px;
  border: none;
  border-radius: 6px;
  background: var(--accent-dark);
  color: #fff;
}

button.ghost {
  margin-top: 8px;
  background: transparent;
  color: var(--accent-dark);
  border: 1px solid var(--accent-dark);
}

.actions {
  display: flex;
  gap: 8px;
  margin-top: 8px;
}

.hint {
  margin: 0;
  color: #8a6d3b;
}

.product-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 16px;
}

.product-card {
  padding: 16px;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--card);
}

.meta {
  margin: 4px 0;
  color: var(--muted);
}

.price {
  margin-top: 8px;
  font-weight: 700;
}
</style>
