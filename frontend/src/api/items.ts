import { api } from "./client";
import type { Item, PaginatedResponse } from "../types/items";

export default class Items {
  static async index(page: number = 1, perPage: number = 10): Promise<PaginatedResponse<Item>> {
    const { data } = await api.get("/api/items", {
      params: {
        page,
        per_page: perPage
      }
    });
    return data;
  }

  static async show(id: number): Promise<Item> {
    const { data } = await api.get(`/api/items/${id}`);
    return data;
  }

  static async create(payload: Omit<Item, "id">): Promise<Item> {
    const { data } = await api.post("/api/items", payload);
    return data;
  }

  static async update(id: number, payload: Partial<Item>): Promise<Item> {
    const { data } = await api.put(`/api/items/${id}`, payload);
    return data;
  }

  static async delete(id: number): Promise<void> {
    await api.delete(`/api/items/${id}`);
  }
}
