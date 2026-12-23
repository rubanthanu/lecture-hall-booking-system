import { useEffect, useState } from "react";
import { AuthContext } from "./AuthContext";
import * as authService from "../services/authService.js";
import api from "../services/api";

export default function AuthProvider({ children }) {
    const [user, setUser] = useState(null);

    async function login(username, password) {
        const userData = await authService.login(username, password);

        setUser(userData);

        return userData;
    }

    async function logout() {
        try {
            await authService.logout();
        } finally {
            setUser(null);
        }
    }

    useEffect(() => {
        const interceptor = api.interceptors.response.use(
            (response) => response,

            async (error) => {
                const request = error.config;

                if (
                    error.response?.status === 401 &&
                    request &&
                    !request._retry
                ) {
                    request._retry = true;

                    try {
                        const token =
                            await authService.refreshAccessToken();

                        request.headers.Authorization = `Bearer ${token}`;

                        return api(request);
                    } catch (refreshError) {
                        setUser(null);
                        await authService.logout().catch(() => {});

                        return Promise.reject(refreshError);
                    }
                }

                return Promise.reject(error);
            }
        );

        return () => {
            api.interceptors.response.eject(interceptor);
        };
    }, []);

    return (
        <AuthContext.Provider
            value={{
                user,
                role: user?.role,
                isAuthenticated: Boolean(user),
                login,
                logout,
            }}
        >
            {children}
        </AuthContext.Provider>
    );
}