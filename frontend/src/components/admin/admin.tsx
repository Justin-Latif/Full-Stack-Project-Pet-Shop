import { useEffect, useState } from "react";
import { getApplications, updateApplicationStatus } from "../../services/apiService";
import "./admin.css";

interface Application {
    id: number;
    applicant_email: string;
    applicant_name: string;
    application_date: string;
    pet_id: number;
    user_id: number;
    status: string;
}

export default function Admin() {
    const [applications, setApplications] = useState<Application[]>([]);
    const [error, setError] = useState("");

    useEffect(() => {
        const fetchApplications = async () => {
            try {
                const applicationList = await getApplications();
                setApplications(applicationList.applications);
            } catch (err) {
                setError("Error getting list of applications");
            }
        };

        fetchApplications();
    }, []);

    const handleStatusChange = async (applicationId: number, newStatus: string) => {
        try {
            await updateApplicationStatus(applicationId, newStatus);
            setApplications(prev =>
                prev.map(app =>
                    app.id === applicationId ? { ...app, status: newStatus } : app
                )
            );
        } catch (err) {
            alert("Failed to update status");
        }
    };

    return (
        <div className="center-page">
            <h2>Admin Dashboard – Applications</h2>
            {error && <p className="error">{error}</p>}

            <div className="cards-container">
                {applications.length === 0 ? (
                    <p>No applications found.</p>
                ) : (
                    applications.map(app => (
                        <div key={app.id} className="app-card">
                            <div className="applicant-name">{app.applicant_name}</div>
                            <div className="app-detail"><strong>Email:</strong> {app.applicant_email}</div>
                            <div className="app-detail"><strong>Pet ID:</strong> {app.pet_id}</div>
                            <div className="app-detail"><strong>Date:</strong> {new Date(app.application_date).toLocaleDateString()}</div>
                            <div className="app-detail"><strong>Status:</strong> <span className={`status ${app.status}`}>{app.status}</span></div>

                            {app.status === "pending" ? (
                                <div className="action-buttons">
                                    <button className="approve-button" onClick={() => handleStatusChange(app.id, "approved")}>Approve</button>
                                    <button className="reject-button" onClick={() => handleStatusChange(app.id, "rejected")}>Reject</button>
                                </div>
                            ) : (
                                <div className="status-label">Application {app.status}</div>
                            )}
                        </div>
                    ))
                )}
            </div>
        </div>
    );
}
