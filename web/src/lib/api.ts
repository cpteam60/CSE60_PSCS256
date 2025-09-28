import axios from "axios";

const apiBase = process.env.NEXT_PUBLIC_API_BASE_URL || "http://127.0.0.1:8010";

export const api = axios.create({
	baseURL: apiBase,
	headers: {
		"Content-Type": "application/json",
	},
});
