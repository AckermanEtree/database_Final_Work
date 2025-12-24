import api from "./api";

export const createComplaint = (payload: {
  order_id: number;
  type: string;
  reason?: string;
}) => api.post("/complaints", payload);

export const fetchComplaints = () => api.get("/complaints");

export const handleComplaint = (complaint_id: number, payload: { status: number; solution?: string }) =>
  api.put(`/complaints/${complaint_id}/handle`, payload);
