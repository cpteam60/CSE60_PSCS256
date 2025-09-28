import { create } from "zustand";

export type ChatRole = "user" | "assistant" | "system";

export interface ChatMessage {
	id: string;
	role: ChatRole;
	content: string;
}

export interface ChatState {
	messages: ChatMessage[];
	currentConversationId: number | null;
	setConversation: (id: number | null) => void;
	addMessage: (msg: Omit<ChatMessage, "id">) => void;
	clear: () => void;
}

export const useChatStore = create<ChatState>((set) => ({
	messages: [],
	currentConversationId: null,
	setConversation: (id) => set({ currentConversationId: id, messages: [] }),
	addMessage: (msg) =>
		set((s) => ({ messages: [...s.messages, { ...msg, id: crypto.randomUUID() }] })),
	clear: () => set({ messages: [] }),
}));
