import api from "./api";

export const fetchProducts = (params?: {
  keyword?: string;
  category_id?: number;
  status?: number | "all";
  owner?: "me";
}) => api.get("/products", { params });

export const createProduct = (payload: {
  product_name: string;
  origin: string;
  price: number;
  category_id?: number;
  description?: string;
  sales_period?: string;
  status?: number;
}) => api.post("/products", payload);

export const updateProduct = (
  product_id: number,
  payload: Partial<{
    product_name: string;
    origin: string;
    price: number;
    category_id: number;
    description: string;
    sales_period: string;
    status: number;
  }>
) => api.put(`/products/${product_id}`, payload);

export const disableProduct = (product_id: number) =>
  api.put(`/products/${product_id}/off`);
