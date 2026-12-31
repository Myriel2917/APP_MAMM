
import { HomePage } from "./features/today";
import { ListsPage } from "./features/items";
import { CalendarPage } from "./features/calendar";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import MainLayout from "./app/MainLayout";

function App() {
  return (
    <BrowserRouter>

      <Routes>
        <Route element={<MainLayout />}>
        <Route path="/" element={<HomePage />} />
        <Route path="/listas" element={<ListsPage />} />
        <Route path="/calendario" element={<CalendarPage />} />
        </Route>
      </Routes>

    </BrowserRouter>
  )
}

export default App
