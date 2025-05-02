import "./Pets.css";
import { useNavigate } from "react-router-dom";
import { getPetList } from "../../services/apiService";
import { useEffect, useState } from "react";
import Questionnaire, {
  AdoptionFormData,
} from "../questionnaire/Questionnaire";
import { submitAdoptionApplication } from "../../services/apiService";

export default function Pets() {
  const [error, setError] = useState("");
  const navigate = useNavigate();
  const [selectedPet, setSelectedPet] = useState<Pet | null>(null);
  const [selectedType, setSelectedType] = useState("all");

  interface Pet {
    id: number;
    name: string;
    type: string;
    breed: string;
    age: number;
    description: string;
  }

  const [pets, setPets] = useState<Pet[]>([]);

  useEffect(() => {
    const fetchPets = async () => {
      try {
        const query = new URLSearchParams(
          selectedType !== "all" ? { type: selectedType } : {}
        ).toString();

        const petList = await getPetList(query);
        setPets(petList.results);
      } catch (err) {
        setError("Error getting list of pets to adopt");
      }
    };

    fetchPets();
  }, [selectedType]);

  const handleAdopt = (pet: Pet) => {
    setSelectedPet(pet);
  };

  const handleSubmitQuestionnaire = async (formData: AdoptionFormData) => {
    try {
      await submitAdoptionApplication({
        pet_id: formData.pet_id,
        applicant_name: formData.applicant_name,
        applicant_email: formData.applicant_email,
        applicant_phone: formData.applicant_phone,
        applicant_address: formData.applicant_address,
      });
      alert(
        `Thank you for your application to adopt ${selectedPet?.name}! We'll contact you soon.`
      );
    } catch (error) {
      let errorMessage = "Submission failed";
      if (error instanceof Error) {
        errorMessage = error.message;
      }
      alert(errorMessage);
    } finally {
      setSelectedPet(null);
    }
  };

  const handleCloseQuestionnaire = () => {
    setSelectedPet(null);
  };

  return (
    <div
      style={{ position: "relative", minHeight: "100vh", paddingTop: "3rem" }}
    >
      <div className="page-actions">
        <button className="back-button" onClick={() => navigate("/login")}>
          Back to Login
        </button>
        <button
          className="application-status"
          onClick={() => navigate("/applications")}
        >
          View Applications
        </button>
      </div>
      <div className="center-page">
        <h2 style={{ textAlign: "center", marginTop: "2rem", color: "#fff" }}>
          Our Pets
        </h2>

        <div className="filter-control">
          <select
            value={selectedType}
            onChange={(e) => setSelectedType(e.target.value)}
            className="type-filter"
          >
            <option value="all">All Pets</option>
            <option value="dog">Dogs</option>
            <option value="cat">Cats</option>
            <option value="other">Other Animals</option>
          </select>
        </div>

        {error && <p style={{ color: "red", marginBottom: "1rem" }}>{error}</p>}
        <div className="pets-container">
          {pets.map((pet) => (
            <div key={pet.id} className="pet-card">
              <div className="pet-name">{pet.name}</div>
              <div className="pet-type">
                {pet.type.charAt(0).toUpperCase() + pet.type.slice(1)} -{" "}
                {pet.breed}
              </div>
              <div className="pet-age">Age: {pet.age}</div>
              <div className="pet-description">{pet.description}</div>
              <button className="adopt-button" onClick={() => handleAdopt(pet)}>
                Adopt Me
              </button>
            </div>
          ))}
        </div>
      </div>

      {selectedPet && (
        <Questionnaire
          petId={selectedPet.id}
          petName={selectedPet.name}
          onClose={handleCloseQuestionnaire}
          onSubmit={handleSubmitQuestionnaire}
        />
      )}
    </div>
  );
}
