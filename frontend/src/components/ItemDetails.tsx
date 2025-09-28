import { type Item } from "../types/items";
import styles from "../styles/itemDetails.module.scss";

type Props = {
  item: Item;
};

export default function ItemDetails({ item }: Props) {
  const formatPrice = (price: string | number) => {
    const numPrice = typeof price === "string" ? parseFloat(price) : price;
    return new Intl.NumberFormat("es-CR", {
      style: "currency",
      currency: "CRC",
    }).format(numPrice);
  };

  const formatDate = (dateString?: string) => {
    if (!dateString) return "N/A";
    return new Intl.DateTimeFormat("es-CR", {
      year: "numeric",
      month: "long",
      day: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    }).format(new Date(dateString));
  };

  return (
    <div className={styles.details}>
      <div className={styles.header}>
        <h3 className={styles.title}>{item.name}</h3>
        <span
          className={`${styles.badge} ${item.stock > 0 ? styles.inStock : styles.outOfStock}`}
        >
          {item.stock > 0 ? "En Stock" : "Agotado"}
        </span>
      </div>

      <div className={styles.description}>
        <h4>Descripción</h4>
        <p>{item.description}</p>
      </div>

      <div className={styles.grid}>
        <div className={styles.stat}>
          <span className={styles.label}>Precio</span>
          <span className={styles.value}>{formatPrice(item.price)}</span>
        </div>

        <div className={styles.stat}>
          <span className={styles.label}>Stock</span>
          <span className={styles.value}>{item.stock} unidades</span>
        </div>

        <div className={styles.stat}>
          <span className={styles.label}>ID</span>
          <span className={styles.value}>#{item.id}</span>
        </div>

        <div className={styles.stat}>
          <span className={styles.label}>Creado</span>
          <span className={styles.value}>{formatDate(item.created_at)}</span>
        </div>

        {item.updated_at && (
          <div className={styles.stat}>
            <span className={styles.label}>Actualizado</span>
            <span className={styles.value}>{formatDate(item.updated_at)}</span>
          </div>
        )}
      </div>
    </div>
  );
}

