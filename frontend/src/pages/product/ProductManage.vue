<template>
  <section class="manage-page">
    <header class="page-header">
      <h2>商品管理</h2>
      <button @click="loadProducts">刷新</button>
    </header>
    <div class="product-grid">
      <article v-for="item in items" :key="item.product_id" class="product-card">
        <h3>{{ item.product_name }}</h3>
        <p class="meta">状态：{{ item.status === 1 ? "上架" : "下架" }}</p>
        <p class="meta">价格：￥{{ item.price ?? "-" }}</p>
        <div class="actions">
          <button @click="toggleStatus(item)">
            {{ item.status === 1 ? "下架" : "上架" }}
          </button>
        </div>
      </article>
    </div>
    <p class="hint">{{ message }}</p>
  </section>
</template>

<script setup lang="ts">
import { onMounted, ref } from "vue";
import { fetchProducts, updateProduct, disableProduct } from "../../services/product";

type ProductItem = {
  product_id: number;
  product_name: string;
  price?: number;
  status: number;
};

const items = ref<ProductItem[]>([]);
const message = ref("");

const loadProducts = async () => {
  const { data } = await fetchProducts({ status: "all", owner: "me" });
  items.value = data.items || [];
};

const toggleStatus = async (item: ProductItem) => {
  message.value = "";
  try {
    if (item.status === 1) {
      await disableProduct(item.product_id);
    } else {
      await updateProduct(item.product_id, { status: 1 });
    }
    await loadProducts();
  } catch (error: any) {
    message.value = error?.response?.data?.message || "操作失败";
  }
};

onMounted(loadProducts);
</script>

<style scoped>
.manage-page {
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

.actions {
  margin-top: 8px;
}

.hint {
  color: var(--accent);
}
</style>
