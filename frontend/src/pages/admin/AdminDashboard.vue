<template>
  <section class="admin-page">
    <header class="page-header">
      <h2>后台管理</h2>
      <button @click="loadComplaints">刷新投诉</button>
    </header>
    <div class="complaint-grid">
      <article v-for="item in items" :key="item.complaint_id" class="complaint-card">
        <h3>投诉 #{{ item.complaint_id }}</h3>
        <p>订单：{{ item.order_id }}</p>
        <p>类型：{{ item.type }}</p>
        <p>原因：{{ item.reason || "-" }}</p>
        <p>状态：{{ item.status }}</p>
        <label>
          处理意见
          <input v-model="item.solution" type="text" />
        </label>
        <label>
          状态
          <select v-model.number="item.status">
            <option :value="0">待处理</option>
            <option :value="1">已处理</option>
          </select>
        </label>
        <button @click="handle(item)">提交处理</button>
      </article>
    </div>
    <p class="hint">{{ message }}</p>
  </section>
</template>

<script setup lang="ts">
import { onMounted, ref } from "vue";
import { fetchComplaints, handleComplaint } from "../../services/complaint";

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

const loadComplaints = async () => {
  const { data } = await fetchComplaints();
  items.value = data.items || [];
};

const handle = async (item: ComplaintItem) => {
  try {
    await handleComplaint(item.complaint_id, {
      status: item.status,
      solution: item.solution || undefined,
    });
    message.value = "已更新";
  } catch (error: any) {
    message.value = error?.response?.data?.message || "处理失败";
  }
};

onMounted(loadComplaints);
</script>

<style scoped>
.admin-page {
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

.complaint-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 16px;
}

.complaint-card {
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

input,
select {
  padding: 8px 10px;
  border: 1px solid var(--border);
  border-radius: 6px;
}

.hint {
  color: var(--accent);
}
</style>
