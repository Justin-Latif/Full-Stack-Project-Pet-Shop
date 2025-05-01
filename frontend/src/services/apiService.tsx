const API_BASE = "http://localhost:5000/api";

export const userLogin = async (username: string, password: string) => {
    const response = await fetch(`${API_BASE}/auth/login`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            username: username,
            password: password,
        }),
    });

    if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Failed to login');
    }

    const data = await response.json();
    
    console.log('API Response Data:', data);
    return data;
};



export const getPetList = async() => {
    const response = await  fetch(`${API_BASE}/pet/search`, {
        method: 'GET',
        headers: {
            'Content-Type': 'application/json',
        },
    });

    if(!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Could not get list of all animals');
    }

    const data = await response.json();

    console.log('API response data:', data);

    return data;
}

export const getApplications = async () => {
    const response = await fetch(`${API_BASE}/adoption/applications`, {
        method: 'GET',
        headers: {
            'Content-Type': 'application/json',
        },
    });

    if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Could not fetch applications');
    }

    const data = await response.json();
    console.log('Fetched applications:', data);
    return data;
};
