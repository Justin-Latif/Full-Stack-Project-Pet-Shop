import { useState } from "react";
import "./questionnaire.css";

interface QuestionnaireProps {
  petId: number;
  petName: string;
  onClose: () => void;
  onSubmit: (formData: AdoptionFormData) => void;
}

export interface AdoptionFormData {
  user_id: string; // This should come from your auth system
  pet_id: number;
  applicant_name: string;
  applicant_email: string;
  applicant_phone?: string; // Optional field
  applicant_address?: string; // Optional field
  status: string; // Default will be 'pending'
  application_date: string;
}

export default function Questionnaire({
  petId,
  petName,
  onClose,
  onSubmit,
}: QuestionnaireProps) {
  const [formData, setFormData] = useState<
    Omit<AdoptionFormData, "user_id" | "pet_id" | "status" | "application_date">
  >({
    applicant_name: "",
    applicant_email: "",
    applicant_phone: "",
    applicant_address: "",
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();

    // In a real app, user_id would come from your authentication system
    const user_id = "current_user_id"; // You'll need to replace this

    const completeFormData: AdoptionFormData = {
      ...formData,
      user_id,
      pet_id: petId,
      status: "pending",
      application_date: new Date().toISOString(),
    };

    onSubmit(completeFormData);
    onClose();
  };

  return (
    <div className="questionnaire-modal">
      <div className="questionnaire-content">
        <button className="close-button" onClick={onClose}>
          ×
        </button>
        <h2>Adoption Application for {petName}</h2>
        <p>Please fill out this form to apply for adopting {petName}.</p>

        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label htmlFor="applicant_name">Full Name:</label>
            <input
              type="text"
              id="applicant_name"
              name="applicant_name"
              value={formData.applicant_name}
              onChange={handleChange}
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="applicant_email">Email:</label>
            <input
              type="email"
              id="applicant_email"
              name="applicant_email"
              value={formData.applicant_email}
              onChange={handleChange}
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="applicant_phone">Phone Number (optional):</label>
            <input
              type="tel"
              id="applicant_phone"
              name="applicant_phone"
              value={formData.applicant_phone}
              onChange={handleChange}
            />
          </div>

          <div className="form-group">
            <label htmlFor="applicant_address">Address (optional):</label>
            <input
              type="text"
              id="applicant_address"
              name="applicant_address"
              value={formData.applicant_address}
              onChange={handleChange}
            />
          </div>

          <div className="form-actions">
            <button type="button" onClick={onClose} className="cancel-button">
              Cancel
            </button>
            <button type="submit" className="submit-button">
              Submit Application
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
