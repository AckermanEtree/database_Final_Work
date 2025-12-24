<template>
  <section class="hero">
    <div class="hero-text">
      <h1>产地直供，时令新鲜</h1>
      <p>从原产地到餐桌，季节限定风味每日上新。</p>
      <div class="hero-tags">
        <span>甄选产地</span>
        <span>当季上新</span>
        <span>安心可追溯</span>
      </div>
    </div>
    <div class="hero-panel">
      <h3>今日精选</h3>
      <ul>
        <li>陕北黄小米 · 秋收当季</li>
        <li>赣南脐橙 · 产地直发</li>
        <li>云南野生菌 · 当天采摘</li>
      </ul>
    </div>
  </section>
</template>

<style scoped>
.hero {
  display: grid;
  gap: 24px;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  padding: 40px;
  border: 1px solid var(--border);
  border-radius: 24px;
  background: linear-gradient(130deg, #fff7e6, #fffaf2);
  box-shadow: var(--shadow);
}

h1 {
  margin: 0 0 12px;
  font-size: 34px;
}

.hero-text p {
  color: var(--muted);
  margin: 0 0 16px;
}

.hero-tags {
  display: flex;
  gap: 10px;
  flex-wrap: wrap;
}

.hero-tags span {
  padding: 6px 12px;
  border-radius: 999px;
  background: var(--accent-soft);
  color: var(--accent-dark);
  font-weight: 600;
  font-size: 12px;
}

.hero-panel {
  padding: 20px;
  border-radius: 18px;
  background: var(--card);
  border: 1px solid var(--border);
}

.hero-panel h3 {
  margin-top: 0;
}

.hero-panel ul {
  padding-left: 18px;
  color: var(--muted);
  margin: 0;
}
</style>
