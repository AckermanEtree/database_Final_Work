<template>
  <section class="product-form">
    <h2>发布商品</h2>
    <form @submit.prevent="submit">
      <label>
        商品名
        <input v-model="form.product_name" type="text" required />
      </label>
      <label>
        产地
        <input v-model="form.origin" type="text" required />
      </label>
      <label>
        价格
        <input v-model.number="form.price" type="number" step="0.01" required />
      </label>
      <label>
        分类
        <select v-model.number="form.category_id">
          <option :value="undefined">请选择</option>
          <option v-for="cat in categories" :key="cat.category_id" :value="cat.category_id">
            {{ cat.category_name }}
          </option>
        </select>
      </label>
      <label>
        销售期
        <input v-model="form.sales_period" type="text" />
      </label>
      <label>
        描述
        <textarea v-model="form.description" rows="3" />
      </label>
      <button type="submit">发布</button>
    </form>
    <p class="hint">{{ message }}</p>
  </section>
</template>

<script setup lang="ts">
import { onMounted, reactive, ref } from "vue";
import { createProduct } from "../../services/product";
import { fetchCategories } from "../../services/category";

const message = ref("");
const categories = ref<{ category_id: number; category_name: string }[]>([]);
const form = reactive({
  product_name: "",
  origin: "",
  price: 0,
  category_id: undefined as number | undefined,
  sales_period: "",
  description: "",
});

const loadCategories = async () => {
  const { data } = await fetchCategories();
  categories.value = data.items || [];
};

const submit = async () => {
  message.value = "";
  if (!localStorage.getItem("access_token")) {
    message.value = "请先登录后再发布";
    return;
  }
  try {
    await createProduct({
      product_name: form.product_name,
      origin: form.origin,
      price: form.price,
      category_id: form.category_id,
      sales_period: form.sales_period || undefined,
      description: form.description || undefined,
    });
    message.value = "发布成功";
  } catch (error: any) {
    message.value = error?.response?.data?.message || "发布失败";
  }
};

onMounted(loadCategories);
</script>

<style scoped>
.product-form {
  max-width: 520px;
  padding: 24px;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--card);
  box-shadow: var(--shadow);
}

form {
  display: grid;
  gap: 12px;
}

label {
  display: grid;
  gap: 6px;
  font-weight: 600;
}

input,
select,
textarea {
  padding: 8px 10px;
  border: 1px solid var(--border);
  border-radius: 6px;
}

button {
  padding: 10px 12px;
  border: none;
  border-radius: 6px;
  background: var(--accent-dark);
  color: #fff;
  font-weight: 600;
}

.hint {
  margin-top: 12px;
  color: var(--accent);
}
</style>
