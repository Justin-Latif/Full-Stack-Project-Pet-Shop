import "./pet.css";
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
  const [selectedPet, setSelectedPet] = useState<Pet | null>(null); // Add this state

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
        const petList = await getPetList();
        setPets(petList.results);
      } catch (err) {
        setError("Error getting list of pets to adopt");
      }
    };

    fetchPets();
  }, []);

  const handleAdopt = (pet: Pet) => {
    // Updated to take the whole pet object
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
      setSelectedPet(null); // This will close the modal in all cases
    }
  };

  const handleCloseQuestionnaire = () => {
    setSelectedPet(null);
  };

  return (
    <div
      style={{ position: "relative", minHeight: "100vh", paddingTop: "3rem" }}
    >
      {/* Back to Login Button */}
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
        {error && <p style={{ color: "red", marginBottom: "1rem" }}>{error}</p>}
        <div className="pets-container">
          {pets.map((pet) => (
            <div key={pet.id} className="pet-card">
              <div className="pet-name">{pet.name}</div>
              <div className="pet-type">
                {pet.type} - {pet.breed}
              </div>
              <div className="pet-age">Age: {pet.age}</div>
              <div className="pet-description">{pet.description}</div>
              <button className="adopt-button" onClick={() => handleAdopt(pet)}>
                {" "}
                {/* Updated to pass whole pet */}
                Adopt Me
              </button>
            </div>
          ))}
        </div>
      </div>

      {/* Add the Questionnaire modal at the bottom of the return statement */}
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
