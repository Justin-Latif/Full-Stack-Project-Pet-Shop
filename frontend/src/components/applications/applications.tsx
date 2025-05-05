import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import { getApplications } from "../../services/apiService"; // ensure this API call exists
import "./applications.css";

interface Application {
    id: number;
    applicant_email: string;
    applicant_name: string;
    application_date: string;
    pet_id: number;
    user_id: number;
    status: string;
}

const adminUserIds = [1];

export default function Applications() {
  const [applications, setApplications] = useState<Application[]>([]);
  const [error, setError] = useState("");
  const navigate = useNavigate();

  useEffect(() => {
    const fetchApplications = async () => {
      try {
        const response = await getApplications();
        const allApps: Application[] = response.applications;
  
        const userIdString = localStorage.getItem("userId");
        if (!userIdString) {
          setApplications([]);
          return;
        }
  
        const userId = parseInt(userIdString, 10);
        const isAdmin = adminUserIds.includes(userId);
  
        const filteredApps = isAdmin
          ? allApps
          : allApps.filter(app => app.user_id === userId);
  
        setApplications(filteredApps);
      } catch (err) {
        setError("Failed to fetch application statuses.");
      }
    };
    fetchApplications();
  }, []);
  

  return (
    <div className="applications-page">
      <button className="back-button" onClick={() => navigate("/pets")}>
        Back to Pets
      </button>
      <h2 className="applications-title">Adoption Applications</h2>
      {error && <p className="error-text">{error}</p>}
      <div className="applications-container">
        {applications.map((app) => (
          <div key={app.id} className="application-card">
          <h3>Applicant: {app.applicant_name}</h3>
          <p><strong>Email:</strong> {app.applicant_email}</p>
          <p><strong>Applied On:</strong> {new Date(app.application_date).toLocaleDateString()}</p>
          <p><strong>Status:</strong> <span className={`status ${app.status.toLowerCase()}`}>{app.status}</span></p>
        </div>        
        ))}
      </div>
    </div>
  );
}
