import { BrowserRouter, Routes, Route } from "react-router-dom";
import Login from "./components/login/Login";
import Pets from "./components/pets/Pets";
import Applications from "./components/applications/applications";
import Admin from "./components/admin/admin";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Login />} />
        <Route path="/login" element={<Login />} />
        <Route path="/pets" element={<Pets />} />
        <Route path="/applications" element={<Applications />} />
        <Route path="/admin" element={<Admin />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
