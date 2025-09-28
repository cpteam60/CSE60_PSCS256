"use client";

import { Providers } from "@/app/providers";
import { Composer } from "@/components/chat/Composer";
import { ConversationList } from "@/components/chat/ConversationList";
import { MessageSection } from "@/components/chat/MessageSection";

export default function ChatPage() {
	return (
		<Providers>
			<div className="mx-auto max-w-6xl grid grid-cols-1 sm:grid-cols-[16rem_1fr] gap-0">
				<ConversationList />
				<div className="p-4 space-y-4">
					<h1 className="text-xl font-semibold">Chat</h1>
					<MessageSection />
					<Composer />
				</div>
			</div>
		</Providers>
	);
}
