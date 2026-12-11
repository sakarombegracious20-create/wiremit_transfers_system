import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000/",
  headers: {
    "Content-Type": "application/json",
  },
});

// POST: Create a money transfer
export const createTransfer = async (transferData) => {
  try {
    const response = await API.post("transfers/", transferData);
    return response.data;
  } catch (error) {
    console.error(
      "Transfer API Error:",
      error.response?.data || error.message
    );

    throw error;
  }
};

export default API;