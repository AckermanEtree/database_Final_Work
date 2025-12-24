import { defineStore } from "pinia";

export const useAppStore = defineStore("app", {
  state: () => ({
    user: null as null | { id: number; role: string },
  }),
  actions: {
    setUser(user: { id: number; role: string } | null) {
      this.user = user;
    },
  },
});
