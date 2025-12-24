<template>
  <section class="auth-card">
    <h2>注册</h2>
    <form @submit.prevent="submit">
      <label>
        用户名
        <input v-model="form.username" type="text" required />
      </label>
      <label>
        密码
        <input v-model="form.password" type="password" required />
      </label>
      <label>
        手机号
        <input v-model="form.phone" type="text" required />
      </label>
      <label>
        角色
        <select v-model="form.role">
          <option value="buyer">买家</option>
          <option value="seller">卖家</option>
        </select>
      </label>
      <button type="submit">注册</button>
    </form>
    <p class="hint">{{ message }}</p>
  </section>
</template>

<script setup lang="ts">
import { reactive, ref } from "vue";
import { useRouter } from "vue-router";
import { register } from "../../services/auth";

const router = useRouter();
const message = ref("");
const form = reactive({
  username: "",
  password: "",
  phone: "",
  role: "buyer",
});

const submit = async () => {
  message.value = "";
  try {
    const { data } = await register({ ...form });
    localStorage.setItem("access_token", data.access_token);
    router.push("/");
  } catch (error: any) {
    message.value = error?.response?.data?.message || "注册失败";
  }
};
</script>

<style scoped>
.auth-card {
  max-width: 360px;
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
select {
  padding: 8px 10px;
  border: 1px solid var(--border);
  border-radius: 6px;
}

button {
  padding: 10px;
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
