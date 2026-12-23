import axios from "axios";
import api, { setAccessToken } from "./api";

const authApi = axios.create({
  baseURL: api.defaults.baseURL,
  timeout: 10000,
});

let refreshToken = null;
let refreshInProgress = null;

export async function login(username, password) {
  const response = await authApi.post("accounts/login/", {
    username,
    password,
  });

  refreshToken = response.data.refresh;
  setAccessToken(response.data.access);

  try {
    return await getCurrentUser();
  } catch (error) {
    await logout().catch(() => {});
    throw error;
  }
}

export async function getCurrentUser() {
  const response = await api.get("accounts/me/");
  return response.data;
}

export function refreshAccessToken() {
  if (!refreshToken) {
    return Promise.reject(new Error("No refresh token"));
  }

  if (!refreshInProgress) {
    refreshInProgress = authApi
      .post("accounts/refresh/", {
        refresh: refreshToken,
      })
      .then((response) => {
        refreshToken = response.data.refresh || refreshToken;

        setAccessToken(response.data.access);

        return response.data.access;
      })
      .finally(() => {
        refreshInProgress = null;
      });
  }

  return refreshInProgress;
}

export async function logout() {
  if (refreshInProgress) {
    await refreshInProgress.catch(() => {});
  }

  const token = refreshToken;

  refreshToken = null;
  setAccessToken(null);

  if (token) {
    await authApi.post("accounts/logout/", {
      refresh: token,
    });
  }
}
