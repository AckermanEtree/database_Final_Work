<template>
  <section class="complaint-page">
    <header class="page-header">
      <h2>我的投诉</h2>
    </header>

    <form class="complaint-form" @submit.prevent="submit">
      <h3>发起投诉</h3>
      <label>
        订单ID
        <input v-model.number="form.order_id" type="number" required />
      </label>
      <label>
        投诉类型
        <input v-model="form.type" type="text" required />
      </label>
      <label>
        投诉原因
        <textarea v-model="form.reason" rows="3" />
      </label>
      <button type="submit">提交投诉</button>
      <p class="hint">{{ message }}</p>
    </form>

    <div class="complaint-list">
      <article v-for="item in items" :key="item.complaint_id" class="complaint-card">
        <h3>投诉 #{{ item.complaint_id }}</h3>
        <p>订单：{{ item.order_id }}</p>
        <p>类型：{{ item.type }}</p>
        <p>原因：{{ item.reason || "-" }}</p>
        <p>处理：{{ item.solution || "未处理" }}</p>
        <p>状态：{{ item.status }}</p>
      </article>
    </div>
  </section>
</template>

<script setup lang="ts">
import { onMounted, reactive, ref } from "vue";
import { createComplaint, fetchComplaints } from "../../services/complaint";

type ComplaintItem = {
  complaint_id: number;
  order_id: number;
  type: string;
  reason?: string;
  solution?: string;
  status: number;
};

const items = ref<ComplaintItem[]>([]);
const message = ref("");
const form = reactive({
  order_id: 0,
  type: "",
  reason: "",
});

const loadComplaints = async () => {
  const { data } = await fetchComplaints();
  items.value = data.items || [];
};

const submit = async () => {
  message.value = "";
  try {
    await createComplaint({
      order_id: form.order_id,
      type: form.type,
      reason: form.reason || undefined,
    });
    message.value = "提交成功";
    await loadComplaints();
  } catch (error: any) {
    message.value = error?.response?.data?.message || "提交失败";
  }
};

onMounted(loadComplaints);
</script>

<style scoped>
.complaint-page {
  display: grid;
  gap: 20px;
}

.complaint-form {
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

input,
textarea {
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

.hint {
  color: var(--accent);
}

.complaint-list {
  display: grid;
  gap: 16px;
}

.complaint-card {
  padding: 16px;
  border: 1px solid var(--border);
  border-radius: 12px;
  background: var(--card);
}
</style>
