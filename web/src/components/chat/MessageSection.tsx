"use client";

import { useEffect } from "react";
import { useQuery } from "@tanstack/react-query";
import { getMessages } from "@/lib/chatService";
import { useChatStore } from "@/store/chat";
import { MessageList } from "@/components/chat/MessageList";

export function MessageSection() {
	const conversationId = useChatStore((s) => s.currentConversationId);
	const localMessages = useChatStore((s) => s.messages);
	const { data } = useQuery({
		queryKey: ["messages", conversationId],
		queryFn: () => (conversationId ? getMessages(conversationId) : Promise.resolve([])),
		enabled: Boolean(conversationId),
		initialData: [],
	});
	// Merge server messages with local volatile messages
	const serverMessages = (data || []).map((m) => ({ id: String(m.id), role: m.role as any, content: m.content }));
	const combined = [...serverMessages, ...localMessages];
	useEffect(() => {
		// on conversation change, clear local messages buffer
		useChatStore.getState().clear();
	}, [conversationId]);
	return <MessageList messages={combined} />;
}
