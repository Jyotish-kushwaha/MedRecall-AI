// api.js

const API_BASE_URL = 'http://127.0.0.1:8000';

export async function apiRequest(endpoint, options = {}) {
    // Inject auth token if available
    const token = localStorage.getItem('token');
    
    const headers = {
        'Content-Type': 'application/json',
        ...options.headers,
    };

    if (token) {
        headers['Authorization'] = `Bearer ${token}`;
    }

    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, {
            ...options,
            headers,
        });

        // Some endpoints (like /login) might use application/x-www-form-urlencoded, handle separately in the component if needed, 
        // but default json is good for most.

        if (!response.ok) {
            let errorMsg = 'An error occurred';
            try {
                const errorData = await response.json();
                if (Array.isArray(errorData.detail)) {
                    // Pydantic validation error array
                    errorMsg = errorData.detail.map(err => `${err.loc.join('.')} - ${err.msg}`).join(', ');
                } else {
                    errorMsg = errorData.detail || errorMsg;
                }
            } catch (e) {
                // Ignore parse error
            }
            throw new Error(errorMsg);
        }

        return await response.json();
    } catch (error) {
        console.error('API Request Error:', error);
        throw error;
    }
}
