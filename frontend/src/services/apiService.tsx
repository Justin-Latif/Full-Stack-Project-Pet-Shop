const API_BASE = "http://localhost:5000/api";

// Auth functions
export const userLogin = async (username: string, password: string) => {
  const response = await fetch(`${API_BASE}/auth/login`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ username, password }),
  });

  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.error || "Login failed");
  }

  const data = await response.json();
  // Store token and user ID for future requests
  if (data.token) {
    localStorage.setItem("token", data.token);
    localStorage.setItem("userId", data.user_id);
  }
  return data;
};

export const userLogout = () => {
  localStorage.removeItem("token");
  localStorage.removeItem("userId");
};

// Pet functions
export const getPetList = async (queryParams = "") => {
  const response = await fetch(`${API_BASE}/pet/search?${queryParams}`, {
    method: "GET",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${localStorage.getItem("token")}`,
    },
  });

  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.error || "Failed to fetch pets");
  }

  return await response.json();
};

// Adoption application functions
export const submitAdoptionApplication = async (applicationData: {
  pet_id: number;
  applicant_name: string;
  applicant_email: string;
  applicant_phone?: string;
  applicant_address?: string;
}) => {
  const token = localStorage.getItem("token");
  if (!token) throw new Error("Authentication required");

  const payload = {
    pet_id: applicationData.pet_id,
    user_id: parseInt(localStorage.getItem("userId") || "0", 10), // Parse to integer
    applicant_name: applicationData.applicant_name,
    applicant_email: applicationData.applicant_email,
    applicant_phone: applicationData.applicant_phone || "",
    applicant_address: applicationData.applicant_address || "",
    status: "pending",
    application_date: new Date().toISOString(),
  };

  const response = await fetch(`${API_BASE}/adoption/application`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
    },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.error || "Application submission failed");
  }

  return await response.json();
};

export const getApplications = async () => {
  const token = localStorage.getItem("token");
  if (!token) throw new Error("Authentication required");

  const response = await fetch(`${API_BASE}/adoption/applications`, {
    method: "GET",
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.error || "Failed to fetch applications");
  }

  return await response.json();
};

export const getApplicationStatus = async (userId: string) => {
  const token = localStorage.getItem("token");
  if (!token) throw new Error("Authentication required");

  const response = await fetch(`${API_BASE}/adoption/status/${userId}`, {
    method: "GET",
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.error || "Failed to fetch application status");
  }

  return await response.json();
};

interface Pet {
  name: string;
  type: string;
  breed: string;
  age: number;
  description: string;
  image_url?: string;
}

export const addPet = async (petData: Pet) => {
    const response = await fetch(`${API_BASE}/pet/`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(petData),
    });

    if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Failed to add pet');
    }

    return await response.json();
};

export const updatePet = async (petId: number, petData: Partial<Pet>) => {
    const response = await fetch(`${API_BASE}/pet/${petId}`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(petData),
    });

    if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Failed to update pet');
    }

    return await response.json();
};

export const deletePet = async (petId: number) => {
    const response = await fetch(`${API_BASE}/pet/${petId}`, {
        method: 'DELETE',
    });

    if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Failed to delete pet');
    }

    return await response.json();
};
=======

export const updateApplicationStatus = async (application_id : number, status: string) => {
  const response = await fetch(`${API_BASE}/admin/application/${application_id}`, {
    method: "PUT",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ application_id, status })
  });

  if(!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.error || "Failed to update application status");
  }

  return await response.json();
};



