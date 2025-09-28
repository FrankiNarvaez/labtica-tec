import { Navigate, Route, Routes } from "react-router-dom";
import ItemsPage from "../pages/ItemsPage";

export function AppRoutes() {
  return (
    <Routes>
      <Route path="/" element={<ItemsPage />} />
      <Route path="/items" element={<ItemsPage />} />
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}
