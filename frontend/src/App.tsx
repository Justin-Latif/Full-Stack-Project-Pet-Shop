import { BrowserRouter, Routes, Route } from "react-router-dom";
import Login from "./components/login/Login";
import Pets from "./components/pets/Pets";
import Applications from "./components/applications/applications";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Login />} />
        <Route path="/login" element={<Login />} />
        <Route path="/pets" element={<Pets />} />
        <Route path="/applications" element={<Applications />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
