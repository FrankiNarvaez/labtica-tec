import { useState } from "react";
import ItemTable from "../components/ItemTable";
import Pagination from "../components/Pagination";
import { useDeleteItem, useItemsList, useCreateItem } from "../hooks/useItems";
import { type ItemSchema } from "../utils/form";
import { useMutation, useQueryClient } from "@tanstack/react-query";
import Items from "../api/items";
import styles from "../styles/page.module.scss";

export default function ItemsPage() {
  const [currentPage, setCurrentPage] = useState(1);
  const [itemsPerPage] = useState(10);
  
  const { data: response, isLoading, isError } = useItemsList(currentPage, itemsPerPage);
  const deleteItem = useDeleteItem();
  const createItem = useCreateItem();

  // Hook personalizado para actualizar items
  const qc = useQueryClient();
  const updateItem = useMutation({
    mutationFn: ({ id, data }: { id: number; data: ItemSchema }) =>
      Items.update(id, data),
    onSuccess: () => qc.invalidateQueries({ queryKey: ["items", "pagination"] }),
  });

  const handleDelete = (id: number) => {
    if (confirm("¿Estás seguro de que quieres eliminar este item?")) {
      deleteItem.mutate(id);
    }
  };

  const handleCreate = async (data: ItemSchema) => {
    await createItem.mutateAsync(data);
  };

  const handleEdit = async (id: number, data: ItemSchema) => {
    await updateItem.mutateAsync({ id, data });
  };

  const handlePageChange = (page: number) => {
    setCurrentPage(page);
    // Scroll to top when changing pages
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  if (isLoading) {
    return (
      <div className={styles.loading}>
        <div className={styles.spinner}></div>
        <p>Cargando items...</p>
      </div>
    );
  }

  if (!response) {
    return <div>No hay datos</div>;
  }

  const { data } = response;

  if (isError) {
    return (
      <div className={styles.error}>
        <h2>Error al cargar los items</h2>
        <p>
          Hubo un problema al conectar con el servidor. Intenta recargar la
          página.
        </p>
        <button onClick={() => window.location.reload()}>Recargar</button>
      </div>
    );
  }

  return (
    <div className={styles.page}>
      <ItemTable
        items={data ?? []}
        onDelete={handleDelete}
        onCreate={handleCreate}
        onEdit={handleEdit}
        loading={
          deleteItem.isPending || createItem.isPending || updateItem.isPending
        }
      />
      
      {/* Componente de paginación */}
      {response.total > itemsPerPage && (
        <Pagination
          currentPage={response.current_page}
          totalPages={response.last_page}
          onPageChange={handlePageChange}
          hasNextPage={!!response.next_page_url}
          hasPrevPage={!!response.prev_page_url}
          totalItems={response.total}
          itemsPerPage={response.per_page}
          fromItem={response.from}
          toItem={response.to}
        />
      )}
    </div>
  );
}
