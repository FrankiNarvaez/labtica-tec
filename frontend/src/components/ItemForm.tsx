import { useForm } from "react-hook-form";
import { itemSchema, type ItemSchema } from "../utils/form";
import { zodResolver } from "@hookform/resolvers/zod";
import styles from "../styles/form.module.scss";

type Props = {
  defaultValues?: Partial<ItemSchema>;
  submitLabel?: string;
  onSubmit: (data: ItemSchema) => void | Promise<void>;
  loading?: boolean;
};

export default function ItemForm({
  defaultValues,
  submitLabel = "Guardar",
  onSubmit,
  loading,
}: Props) {
  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm<ItemSchema>({
    resolver: zodResolver(itemSchema),
    defaultValues: defaultValues ?? {
      name: "",
      description: "",
      price: 0,
      stock: 0,
    },
  });

  return (
    <form className={styles.form} onSubmit={handleSubmit(onSubmit)}>
      <div className={styles.field}>
        <label>Nombre</label>
        <input {...register("name")} placeholder="Nombre del item" />
        {errors.name && (
          <small className={styles.error}>{errors.name.message}</small>
        )}
      </div>

      <div className={styles.field}>
        <label>Descripción</label>
        <textarea
          {...register("description")}
          placeholder="Breve descripción"
          rows={3}
        />
        {errors.description && (
          <small className={styles.error}>{errors.description.message}</small>
        )}
      </div>

      <div className={styles.formRow}>
        <div className={styles.field}>
          <label>Precio</label>
          <input
            {...register("price", { valueAsNumber: true })}
            type="number"
            step="0.01"
            min="0"
            placeholder="0.00"
          />
          {errors.price && (
            <small className={styles.error}>{errors.price.message}</small>
          )}
        </div>

        <div className={styles.field}>
          <label>Stock</label>
          <input
            {...register("stock", { valueAsNumber: true })}
            type="number"
            min="0"
            placeholder="0"
          />
          {errors.stock && (
            <small className={styles.error}>{errors.stock.message}</small>
          )}
        </div>
      </div>

      <div className={styles.formActions}>
        <button type="submit" disabled={loading} className="btn-primary">
          {loading ? "Guardando..." : submitLabel}
        </button>
      </div>
    </form>
  );
}
