import z from "zod";

export const itemSchema = z.object({
  name: z
    .string({ message: "El nombre es requerido" })
    .trim()
    .min(4, { message: "El nombre debe tener al menos 4 caracteres" })
    .max(255, { message: "El nombre no puede exceder 255 caracteres" })
    .refine((value) => !/^\d+$/.test(value), {
      message: "El nombre no puede contener solo números",
    }),
  description: z
    .string({ message: "La descripción es requerida" })
    .trim()
    .min(5, { message: "La descripción debe tener al menos 5 caracteres" }),
  price: z
    .number({ 
      message: "El precio es requerido",
    })
    .min(0, { message: "El precio no puede ser negativo" }),
  stock: z
    .number({
      message: "El stock es requerido",
    })
    .int({ message: "El stock debe ser un número entero" })
    .min(0, { message: "El stock no puede ser negativo" }),
});

export type ItemSchema = z.infer<typeof itemSchema>;