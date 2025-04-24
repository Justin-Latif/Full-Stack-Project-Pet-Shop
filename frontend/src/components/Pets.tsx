import { useNavigate } from "react-router-dom";

export default function Pets() {
  const pets = [
    { id: 1, name: "Fluffy", type: "Cat" },
    { id: 2, name: "Rex", type: "Dog" },
    { id: 3, name: "Tweety", type: "Bird" },
  ];

  const navigate = useNavigate();

  const handleLogout = () => {
    // Clear any authentication tokens if stored
    localStorage.removeItem("authToken");
    // Redirect to login page
    navigate("/login");
  };

  return (
    <div style={{ maxWidth: "600px", margin: "50px auto" }}>
      <div
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          marginBottom: "20px",
        }}
      >
        <h2>Our Pets</h2>
        <button
          onClick={handleLogout}
          style={{
            padding: "8px 16px",
            background: "#dc3545",
            color: "white",
            border: "none",
            borderRadius: "4px",
            cursor: "pointer",
            transition: "background-color 0.2s",
          }}
          onMouseOver={(e) =>
            (e.currentTarget.style.backgroundColor = "#c82333")
          }
          onMouseOut={(e) =>
            (e.currentTarget.style.backgroundColor = "#dc3545")
          }
        >
          Log Out
        </button>
      </div>

      <ul style={{ listStyle: "none", padding: 0 }}>
        {pets.map((pet) => (
          <li
            key={pet.id}
            style={{
              padding: "10px",
              borderBottom: "1px solid #eee",
              display: "flex",
              justifyContent: "space-between",
            }}
          >
            <span>
              <strong>{pet.name}</strong> - {pet.type}
            </span>
          </li>
        ))}
      </ul>
    </div>
  );
}
