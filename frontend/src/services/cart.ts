import api from "./api";

export const fetchCart = () => api.get("/cart");

export const addToCart = (payload: { product_id: number; quantity: number }) =>
  api.post("/cart", payload);

export const updateCartItem = (cart_id: number, quantity: number) =>
  api.put(`/cart/${cart_id}`, { quantity });

export const deleteCartItem = (cart_id: number) =>
  api.delete(`/cart/${cart_id}`);
