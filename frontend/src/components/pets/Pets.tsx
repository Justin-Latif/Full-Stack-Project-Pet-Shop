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
    image_url: string;
    is_adopted: boolean;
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
    if (pet.is_adopted) {
      alert("This pet has already been adopted!");
      return;
    }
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
      // Refresh pet list to update adoption status
      const updatedList = await getPetList();
      setPets(updatedList.results);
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
            <div className="pet-card">
              <div className="pet-image-container">
                {pet.image_url ? (
                  <img
                    src={pet.image_url}
                    alt={pet.name}
                    className="pet-image"
                    onError={(e) => {
                      const container = e.currentTarget.parentElement;
                      if (container) {
                        container.innerHTML =
                          '<div class="image-fallback">Image not available</div>';
                      }
                    }}
                  />
                ) : (
                  <div className="image-fallback">No image available</div>
                )}
              </div>
              <div className="pet-card-content">
                <div className="pet-name">{pet.name}</div>
                <div className="pet-type">
                  {pet.type.charAt(0).toUpperCase() + pet.type.slice(1)} -{" "}
                  {pet.breed}
                </div>
                <div className="pet-meta">
                  <span className="pet-age">Age: {pet.age}</span>
                  {pet.is_adopted && (
                    <span className="adopted-label">Adopted</span>
                  )}
                </div>
                <div className="pet-description">{pet.description}</div>
                <button
                  className={`adopt-button ${pet.is_adopted ? "disabled" : ""}`}
                  onClick={() => handleAdopt(pet)}
                  disabled={pet.is_adopted}
                >
                  {pet.is_adopted ? "Already Adopted" : "Adopt Me"}
                </button>
              </div>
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
