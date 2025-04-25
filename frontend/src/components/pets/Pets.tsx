import './pet.css';
import { useNavigate } from 'react-router-dom';

export default function Pets() {
  const navigate = useNavigate();
  const pets = [
    { id: 1, name: "Fluffy", type: "Cat" },
    { id: 2, name: "Rex", type: "Dog" },
    { id: 3, name: "Tweety", type: "Bird" },
    { id: 4, name: "Chomper", type: "Rat" },
  ];

  const handleAdopt = (petName: string) => {
    alert(`You clicked Adopt on ${petName}`);
    // You can later replace this with navigation or an API call
  };

  return (
    <div style={{ position: "relative", minHeight: "100vh", paddingTop: "3rem" }}>
      {/* Back to Login Button */}
      <button className="back-button" onClick={() => navigate("/login")}>
        Back to Login
      </button>
      <div className="center-page">
      <h2 style={{ textAlign: "center", marginTop: "2rem", color: "#fff" }}>Our Pets</h2>
      <div className="pets-container">
        {pets.map((pet) => (
          <div key={pet.id} className="pet-card">
            <div className="pet-name">{pet.name}</div>
            <div className="pet-type">{pet.type}</div>
            <button className="adopt-button" onClick={() => handleAdopt(pet.name)}>
              Adopt Me
            </button>
          </div>
        ))}
      </div>
      </div>
    </div>
  );
}
