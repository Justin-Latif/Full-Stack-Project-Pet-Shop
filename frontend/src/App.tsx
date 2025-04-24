import { BrowserRouter, Routes, Route } from "react-router-dom";
import Login from "./components/Login";
import Pets from "./components/Pets";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Login />} />
        <Route path="/login" element={<Login />} />
        <Route path="/pets" element={<Pets />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
