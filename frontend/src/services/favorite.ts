import api from "./api";

export const fetchFavorites = () => api.get("/favorites");

export const addFavorite = (product_id: number) =>
  api.post("/favorites", { product_id });

export const deleteFavorite = (favorite_id: number) =>
  api.delete(`/favorites/${favorite_id}`);
