export default function Pets() {
  const pets = [
    { id: 1, name: "Fluffy", type: "Cat" },
    { id: 2, name: "Rex", type: "Dog" },
    { id: 3, name: "Tweety", type: "Bird" },
  ];

  return (
    <div style={{ maxWidth: "600px", margin: "50px auto" }}>
      <h2>Our Pets</h2>
      <ul style={{ listStyle: "none", padding: 0 }}>
        {pets.map((pet) => (
          <li
            key={pet.id}
            style={{ padding: "10px", borderBottom: "1px solid #eee" }}
          >
            <strong>{pet.name}</strong> - {pet.type}
          </li>
        ))}
      </ul>
    </div>
  );
}
