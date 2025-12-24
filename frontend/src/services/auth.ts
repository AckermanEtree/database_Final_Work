import api from "./api";

export const login = (payload: { username: string; password: string }) =>
  api.post("/auth/login", payload);

export const register = (payload: {
  username: string;
  password: string;
  phone: string;
  role: string;
}) => api.post("/auth/register", payload);

export const getMe = () => api.get("/auth/me");
