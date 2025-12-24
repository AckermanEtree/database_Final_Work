<template>
  <section class="cart-page">
    <header class="page-header">
      <h2>购物车</h2>
    </header>
    <p class="hint">{{ message }}</p>

    <div class="cart-list">
      <article v-for="item in items" :key="item.cart_id" class="cart-card">
        <h3>{{ item.product_name }}</h3>
        <p class="meta">产地：{{ item.origin }}</p>
        <p class="meta">单价：￥{{ item.price ?? "-" }}</p>
        <label>
          数量
          <input
            v-model.number="item.quantity"
            type="number"
            min="1"
            @change="updateQuantity(item)"
          />
        </label>
        <button class="danger" @click="removeItem(item.cart_id)">移除</button>
      </article>
    </div>

    <div class="checkout">
      <h3>从购物车下单</h3>
      <input v-model="address" placeholder="填写收货地址" />
      <button @click="checkout">生成订单</button>
      <p class="hint">{{ message }}</p>
    </div>
  </section>
</template>

<script setup lang="ts">
import { onMounted, ref } from "vue";
import { fetchCart, updateCartItem, deleteCartItem } from "../../services/cart";
import { createOrderFromCart } from "../../services/order";

type CartItem = {
  cart_id: number;
  product_id: number;
  product_name: string;
  origin: string;
  price?: number;
  quantity: number;
};

const items = ref<CartItem[]>([]);
const address = ref("");
const message = ref("");

const loadCart = async () => {
  if (!localStorage.getItem("access_token")) {
    message.value = "请先登录再查看购物车";
    return;
  }
  const { data } = await fetchCart();
  items.value = data.items || [];
};

const updateQuantity = async (item: CartItem) => {
  if (!localStorage.getItem("access_token")) {
    message.value = "请先登录再操作购物车";
    return;
  }
  try {
    await updateCartItem(item.cart_id, item.quantity);
  } catch (error: any) {
    message.value = error?.response?.data?.message || "更新失败";
  }
};

const removeItem = async (cartId: number) => {
  if (!localStorage.getItem("access_token")) {
    message.value = "请先登录再操作购物车";
    return;
  }
  try {
    await deleteCartItem(cartId);
    await loadCart();
  } catch (error: any) {
    message.value = error?.response?.data?.message || "删除失败";
  }
};

const checkout = async () => {
  message.value = "";
  if (!localStorage.getItem("access_token")) {
    message.value = "请先登录再下单";
    return;
  }
  try {
    await createOrderFromCart(address.value);
    message.value = "下单成功";
    address.value = "";
    await loadCart();
  } catch (error: any) {
    message.value = error?.response?.data?.message || "下单失败";
  }
};

onMounted(loadCart);
</script>

<style scoped>
.cart-page {
  display: grid;
  gap: 20px;
}

.cart-list {
  display: grid;
  gap: 16px;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
}

.cart-card {
  padding: 16px;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--card);
  display: grid;
  gap: 8px;
}

label {
  display: grid;
  gap: 6px;
  font-weight: 600;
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

button.danger {
  background: var(--danger);
}

.checkout {
  max-width: 420px;
  padding: 16px;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--card);
  display: grid;
  gap: 8px;
}

.hint {
  color: var(--accent);
}

.meta {
  margin: 0;
  color: var(--muted);
}
</style>
