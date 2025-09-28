import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import Items from "../api/items";
import type { Item, PaginatedResponse } from "../types/items";
import type { ItemSchema } from "../utils/form";

export function useItemsList(page: number = 1, perPage: number = 10) {
  return useQuery<PaginatedResponse<Item>>({
    queryKey: ["items", "pagination", page, perPage],
    queryFn: () => Items.index(page, perPage),
  });
}

export function useItemDetail(id: number) {
  return useQuery<Item>({
    queryKey: ["items", id],
    queryFn: () => Items.show(id),
    enabled: !!id,
  });
}

export function useCreateItem() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (payload: ItemSchema) => Items.create(payload),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["items", "pagination"] }),
  });
}

export function useUpdateItem(id: number) {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (payload: Partial<Item>) => Items.update(id, payload),
    onSuccess: () => {
      qc.invalidateQueries({ queryKey: ["items", "pagination"] });
      qc.invalidateQueries({ queryKey: ["items", id] });
    },
  });
}

export function useDeleteItem() {
  const qc = useQueryClient();
  return useMutation({
    mutationFn: (id: number) => Items.delete(id),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["items", "pagination"] }),
  });
}
