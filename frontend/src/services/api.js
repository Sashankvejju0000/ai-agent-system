import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export const runAgent = async (goal) => {
  const response = await API.post("/run-agent", { goal });
  return response.data;
};
