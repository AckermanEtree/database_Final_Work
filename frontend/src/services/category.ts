import api from "./api";

export const fetchCategories = () => api.get("/categories");

export const createCategory = (payload: {
  category_name: string;
  description?: string;
}) => api.post("/categories", payload);
