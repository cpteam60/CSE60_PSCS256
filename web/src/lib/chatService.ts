import { api } from "./api";

export interface ChatMessageDTO {
	role: string;
	content: string;
}

export interface CompleteChatPayload {
	messages: ChatMessageDTO[];
	conversationId?: number;
	imageAnalysis?: any;
}

// NOTE: React Query mutationFn receives exactly ONE variables argument.
// Accept a single payload object to avoid 422 caused by missing fields.
export async function completeChat(payload: CompleteChatPayload) {
	const { messages, conversationId, imageAnalysis } = payload;
	const res = await api.post("/chat/complete", {
		messages,
		conversation_id: conversationId,
		image_analysis: imageAnalysis,
	});
	return res.data as { reply: string };
}

export async function analyzeImage(file: File) {
	const form = new FormData();
	form.append("file", file);
	const res = await api.post("/vision/analyze", form, {
		headers: { "Content-Type": "multipart/form-data" },
	});
	return res.data as { 
		filename: string; 
		status: string; 
		analysis: {
			objects: Array<{class: string, confidence: number, bbox: number[]}>;
			labels: string[];
			caption: string;
			yolo_loaded: boolean;
			clip_loaded: boolean;
			model_used: string;
		}
	};
}

export async function createConversation(title?: string, user_id?: number) {
	const res = await api.post("/chat/conversations", { title, user_id });
	return res.data as { id: number; title?: string };
}

export async function listConversations(user_id?: number) {
	const res = await api.get("/chat/conversations", { params: { user_id } });
	return res.data as Array<{ id: number; title?: string }>;
}

export async function addMessage(conversation_id: number, role: string, content: string) {
	const res = await api.post(`/chat/conversations/${conversation_id}/messages`, { role, content });
	return res.data as { id: number; role: string; content: string };
}

export async function getMessages(conversation_id: number) {
	const res = await api.get(`/chat/conversations/${conversation_id}/messages`);
	return res.data as Array<{ id: number; role: string; content: string }>;
}
