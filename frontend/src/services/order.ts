import api from "./api";

export const createOrder = (payload: {
  address: string;
  items: Array<{ product_id: number; quantity: number; unit_price: number }>;
}) => api.post("/orders", payload);

export const fetchOrders = () => api.get("/orders");

export const updateOrderStatus = (order_id: number, status: number) =>
  api.put(`/orders/${order_id}/status`, { status });

export const createOrderFromCart = (address: string) =>
  api.post("/orders", { address, from_cart: true });
