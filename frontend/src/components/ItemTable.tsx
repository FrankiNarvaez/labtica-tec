import type { Item } from "../types/items";
import { useState } from "react";
import Modal from "./Modal";
import ItemDetails from "./ItemDetails";
import ItemForm from "./ItemForm";
import { type ItemSchema } from "../utils/form";
import styles from "../styles/table.module.scss";

type Props = {
  items: Item[];
  onDelete: (id: number) => void;
  onEdit: (id: number, data: ItemSchema) => void;
  onCreate: (data: ItemSchema) => void;
  loading?: boolean;
};

export default function ItemTable({
  items,
  onDelete,
  onEdit,
  onCreate,
  loading,
}: Props) {
  const [selectedItem, setSelectedItem] = useState<Item | null>(null);
  const [editingItem, setEditingItem] = useState<Item | null>(null);
  const [showCreateModal, setShowCreateModal] = useState(false);

  const formatPrice = (price: string | number) => {
    const numPrice = typeof price === "string" ? parseFloat(price) : price;
    return new Intl.NumberFormat("es-CR", {
      style: "currency",
      currency: "CRC",
    }).format(numPrice);
  };

  const handleEdit = async (data: ItemSchema) => {
    if (editingItem) {
      await onEdit(editingItem.id, data);
      setEditingItem(null);
    }
  };

  const handleCreate = async (data: ItemSchema) => {
    await onCreate(data);
    setShowCreateModal(false);
  };

  return (
    <div className={styles.tableWrap}>
      <div className={styles.header}>
        <h2>Gestión de Items</h2>
        <button
          className={styles.btnPrimary}
          onClick={() => setShowCreateModal(true)}
        >
          + Nuevo Item
        </button>
      </div>

      <div className={styles.tableContainer}>
        <table className={styles.table}>
          <thead>
            <tr>
              <th>ID</th>
              <th>Nombre</th>
              <th>Precio</th>
              <th>Stock</th>
              <th>Estado</th>
              <th>Acciones</th>
            </tr>
          </thead>
          <tbody>
            {items.map((item) => (
              <tr key={item.id}>
                <td>{item.id}</td>
                <td className={styles.itemName}>{item.name}</td>
                <td className={styles.price}>{formatPrice(item.price)}</td>
                <td className={styles.stock}>{item.stock}</td>
                <td>
                  <span
                    className={`${styles.badge} ${
                      item.stock > 0 ? styles.inStock : styles.outOfStock
                    }`}
                  >
                    {item.stock > 0 ? "En Stock" : "Agotado"}
                  </span>
                </td>
                <td className={styles.actions}>
                  <button
                    className={styles.btnSecondary}
                    onClick={() => setSelectedItem(item)}
                  >
                    Ver
                  </button>
                  <button
                    className={styles.btnEdit}
                    onClick={() => setEditingItem(item)}
                  >
                    Editar
                  </button>
                  <button
                    className={styles.btnDanger}
                    onClick={() => onDelete(item.id)}
                  >
                    Eliminar
                  </button>
                </td>
              </tr>
            ))}
            {items.length === 0 && (
              <tr>
                <td colSpan={6} className={styles.empty}>
                  <div className={styles.emptyState}>
                    <h3>No hay items</h3>
                    <p>Agrega tu primer item para comenzar</p>
                    <button
                      className={styles.btnPrimary}
                      onClick={() => setShowCreateModal(true)}
                    >
                      Crear Item
                    </button>
                  </div>
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>

      {/* Detail modal */}
      <Modal
        isOpen={selectedItem !== null}
        onClose={() => setSelectedItem(null)}
        title="Detalles del Item"
        size="md"
      >
        {selectedItem && <ItemDetails item={selectedItem} />}
      </Modal>

      {/* Edit Modal */}
      <Modal
        isOpen={editingItem !== null}
        onClose={() => setEditingItem(null)}
        title="Editar Item"
        size="md"
      >
        {editingItem && (
          <ItemForm
            defaultValues={{
              ...editingItem,
              price:
                typeof editingItem.price === "string"
                  ? parseFloat(editingItem.price)
                  : editingItem.price,
            }}
            onSubmit={handleEdit}
            submitLabel="Actualizar"
            loading={loading}
          />
        )}
      </Modal>

      {/* Create Modal */}
      <Modal
        isOpen={showCreateModal}
        onClose={() => setShowCreateModal(false)}
        title="Crear Nuevo Item"
        size="md"
      >
        <ItemForm
          onSubmit={handleCreate}
          submitLabel="Crear Item"
          loading={loading}
        />
      </Modal>
    </div>
  );
}
