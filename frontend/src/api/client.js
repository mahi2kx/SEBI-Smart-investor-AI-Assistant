import axios from "axios";

const API_BASE_URL = process.env.REACT_APP_API_URL || "http://localhost:8000";

const client = axios.create({ baseURL: API_BASE_URL });

client.interceptors.request.use((config) => {
  const token = localStorage.getItem("access_token");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

export const signup = (data) => client.post("/api/auth/signup", data);

export const login = (email, password) => {
  const form = new URLSearchParams();
  form.append("username", email);
  form.append("password", password);
  return client.post("/api/auth/login", form, {
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
  });
};

export const getMe = () => client.get("/api/auth/me");

export const getHoldings = () => client.get("/api/portfolio/holdings");
export const addHolding = (data) => client.post("/api/portfolio/holdings", data);
export const deleteHolding = (id) => client.delete(`/api/portfolio/holdings/${id}`);

export const sendChat = (message, agent = "orchestrator") =>
  client.post("/api/chat/", { message, agent });

export const getChatHistory = () => client.get("/api/chat/history");

export default client;
