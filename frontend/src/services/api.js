
import axios from "axios";

const API_BASE_URL = "/api";

const api = axios.create({
    baseURL: API_BASE_URL,
    withCredentials: true,
    headers: {
        "Content-Type": "application/json"
    }
});

// Automatically attach a CSRF token to protected requests
api.interceptors.request.use(async (config) => {
    const method = (config.method || "get").toLowerCase();

    const protectedMethods = ["post", "put", "patch", "delete"];

    if (protectedMethods.includes(method)) {
        const response = await api.get("/auth/csrf");

        const csrfToken = response.data.csrf_token;

        config.headers = config.headers || {};
        config.headers["X-CSRFToken"] = csrfToken;
    }

    return config;
});

export default api;
