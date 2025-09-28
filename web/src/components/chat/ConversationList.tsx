"use client";

import { useEffect } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { createConversation, listConversations } from "@/lib/chatService";
import { useChatStore } from "@/store/chat";

export function ConversationList() {
	const qc = useQueryClient();
	const current = useChatStore((s) => s.currentConversationId);
	const setCurrentConversationId = useChatStore((s) => s.setConversation);

	const { data } = useQuery({
		queryKey: ["conversations"],
		queryFn: () => listConversations(),
		initialData: [],
	});

	const createMut = useMutation({
		mutationFn: () => createConversation("New chat"),
		onSuccess: async (c) => {
			await qc.invalidateQueries({ queryKey: ["conversations"] });
			setCurrentConversationId(c.id);
		},
	});

	useEffect(() => {
		if (!current && data && data.length > 0) setCurrentConversationId(data[0].id);
	}, [current, data, setCurrentConversationId]);

	return (
		<aside className="border-r w-full sm:w-64 shrink-0 p-3 space-y-2">
			<div className="flex items-center justify-between mb-2">
				<h2 className="font-semibold text-sm">Conversations</h2>
				<button className="border rounded px-2 py-1 text-sm" onClick={() => createMut.mutate()}>
					New
				</button>
			</div>
			<nav className="space-y-1">
				{data?.map((c) => (
					<button
						key={c.id}
						onClick={() => setCurrentConversationId(c.id)}
						className={`block w-full text-left rounded px-2 py-1 text-sm border ${current === c.id ? "bg-gray-100 dark:bg-gray-800" : ""}`}
					>
						{c.title || `Chat ${c.id}`}
					</button>
				))}
			</nav>
		</aside>
	);
}
