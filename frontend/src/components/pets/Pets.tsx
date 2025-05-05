import "./Pets.css";
import { useNavigate } from "react-router-dom";
import {
  getPetList,
  addPet,
  updatePet,
  deletePet,
  submitAdoptionApplication,
} from "../../services/apiService";
import { useEffect, useState } from "react";
import Questionnaire, {
  AdoptionFormData,
} from "../questionnaire/Questionnaire";

export default function Pets() {
  const [error, setError] = useState("");
  const [pets, setPets] = useState<Pet[]>([]);
  const [selectedPet, setSelectedPet] = useState<Pet | null>(null);
  const [selectedType, setSelectedType] = useState("all");

  const [formPet, setFormPet] = useState<Partial<Pet>>({});
  const [editingPetId, setEditingPetId] = useState<number | null>(null);

  const navigate = useNavigate();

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

  useEffect(() => {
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

  const handleFormChange = (
    e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>
  ) => {
    const { name, value } = e.target;
    setFormPet({ ...formPet, [name]: name === "age" ? parseInt(value) : value });
  };

  const handlePetFormSubmit = async () => {
    try {
      if (editingPetId !== null) {
        await updatePet(editingPetId, formPet);
      } else {
        await addPet(formPet);
      }
      setFormPet({});
      setEditingPetId(null);
      fetchPets();
    } catch (err) {
      alert("Failed to save pet");
    }
  };

  const handleEditPet = (pet: Pet) => {
    setFormPet(pet);
    setEditingPetId(pet.id);
  };

  const handleDeletePet = async (id: number) => {
    try {
      await deletePet(id);
      fetchPets();
    } catch {
      alert("Failed to delete pet");
    }
  };

  return (
    <div style={{ position: "relative", minHeight: "100vh", paddingTop: "3rem" }}>
      <div className="page-actions">
        <button className="back-button" onClick={() => navigate("/login")}>
          Back to Login
        </button>
        <button className="application-status" onClick={() => navigate("/applications")}>
          View Applications
        </button>
      </div>

      <div className="center-page">
        <h2 style={{ textAlign: "center", marginTop: "2rem", color: "#fff" }}>Our Pets</h2>

        {/* Pet Form */}
        <div className="form-container">
          <h3>{editingPetId ? "Edit Pet" : "Add Pet"}</h3>
          <input
            name="name"
            placeholder="Name"
            value={formPet.name || ""}
            onChange={handleFormChange}
          />
          <input
            name="type"
            placeholder="Type"
            value={formPet.type || ""}
            onChange={handleFormChange}
          />
          <input
            name="breed"
            placeholder="Breed"
            value={formPet.breed || ""}
            onChange={handleFormChange}
          />
          <input
            name="age"
            type="number"
            placeholder="Age"
            value={formPet.age || ""}
            onChange={handleFormChange}
          />
          <textarea
            name="description"
            placeholder="Description"
            value={formPet.description || ""}
            onChange={handleFormChange}
          />
          <button onClick={handlePetFormSubmit}>
            {editingPetId ? "Update Pet" : "Add Pet"}
          </button>
        </div>

        {/* Filter */}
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

        {/* Pet Cards */}
        <div className="pets-container">
          {pets.map((pet) => (
            <div key={pet.id} className="pet-card">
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
                  {pet.type.charAt(0).toUpperCase() + pet.type.slice(1)} - {pet.breed}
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
                <button onClick={() => handleEditPet(pet)}>Edit</button>
                <button onClick={() => handleDeletePet(pet.id)}>Delete</button>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Adoption Form */}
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
