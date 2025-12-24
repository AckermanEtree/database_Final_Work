<template>
  <section class="order-page">
    <header class="page-header">
      <h2>我的订单</h2>
    </header>

    <form class="order-form" @submit.prevent="submit">
      <h3>快速下单</h3>
      <label>
        收货地址
        <input v-model="form.address" type="text" required />
      </label>
      <label>
        商品ID
        <input v-model.number="form.product_id" type="number" required />
      </label>
      <label>
        数量
        <input v-model.number="form.quantity" type="number" min="1" required />
      </label>
      <label>
        单价
        <input v-model.number="form.unit_price" type="number" step="0.01" required />
      </label>
      <button type="submit">提交订单</button>
      <p class="hint">{{ message }}</p>
    </form>

    <div class="order-list">
      <article v-for="order in orders" :key="order.order_id" class="order-card">
        <header>
          <strong>订单号 #{{ order.order_id }}</strong>
          <span>状态：{{ order.status }}</span>
        </header>
        <p>地址：{{ order.address }}</p>
        <p>总额：￥{{ order.total_amount ?? "-" }}</p>
        <div class="actions">
          <button v-if="role === 'buyer' && order.status === 0" @click="payOrder(order.order_id)">
            支付
          </button>
          <button v-if="role === 'seller' && order.status === 1" @click="shipOrder(order.order_id)">
            发货
          </button>
          <button v-if="role === 'buyer' && order.status === 2" @click="confirmOrder(order.order_id)">
            确认收货
          </button>
        </div>
        <ul>
          <li v-for="detail in order.details" :key="detail.detail_id">
            {{ detail.product_name }} x {{ detail.quantity }} （￥{{ detail.unit_price }}）
          </li>
        </ul>
      </article>
    </div>
  </section>
</template>

<script setup lang="ts">
import { onMounted, reactive, ref } from "vue";
import { createOrder, fetchOrders, updateOrderStatus } from "../../services/order";
import { getMe } from "../../services/auth";

type OrderDetail = {
  detail_id: number;
  product_name: string;
  quantity: number;
  unit_price: number;
};

type OrderItem = {
  order_id: number;
  address: string;
  status: number;
  total_amount?: number;
  details: OrderDetail[];
};

const orders = ref<OrderItem[]>([]);
const message = ref("");
const role = ref("");
const form = reactive({
  address: "",
  product_id: 0,
  quantity: 1,
  unit_price: 0,
});

const loadOrders = async () => {
  const { data } = await fetchOrders();
  orders.value = data.items || [];
};

const loadMe = async () => {
  try {
    const { data } = await getMe();
    role.value = data.user?.role || "";
  } catch {
    role.value = "";
  }
};

const payOrder = async (orderId: number) => {
  await updateOrderStatus(orderId, 1);
  await loadOrders();
};

const shipOrder = async (orderId: number) => {
  await updateOrderStatus(orderId, 2);
  await loadOrders();
};

const confirmOrder = async (orderId: number) => {
  await updateOrderStatus(orderId, 3);
  await loadOrders();
};

const submit = async () => {
  message.value = "";
  try {
    await createOrder({
      address: form.address,
      items: [
        {
          product_id: form.product_id,
          quantity: form.quantity,
          unit_price: form.unit_price,
        },
      ],
    });
    message.value = "下单成功";
    await loadOrders();
  } catch (error: any) {
    message.value = error?.response?.data?.message || "下单失败";
  }
};

onMounted(async () => {
  await loadMe();
  await loadOrders();
});
</script>

<style scoped>
.order-page {
  display: grid;
  gap: 24px;
}

.order-form {
  max-width: 420px;
  padding: 20px;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--card);
  box-shadow: var(--shadow);
  display: grid;
  gap: 12px;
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

.actions {
  display: flex;
  gap: 8px;
  margin: 8px 0;
}

.hint {
  color: var(--accent);
}

.order-list {
  display: grid;
  gap: 16px;
}

.order-card {
  padding: 16px;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--card);
}

.order-card header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 8px;
}

ul {
  margin: 8px 0 0;
  padding-left: 18px;
}
</style>
