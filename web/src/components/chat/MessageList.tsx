import { ChatMessage } from "@/store/chat";

function Avatar({ role }: { role: string }) {
	const letter = role.startsWith("user") ? "U" : role.startsWith("assistant") ? "A" : "S";
	return (
		<div className="w-8 h-8 rounded-full bg-gray-200 dark:bg-gray-700 flex items-center justify-center text-xs font-semibold">
			{letter}
		</div>
	);
}

export function MessageList({ messages }: { messages: ChatMessage[] }) {
	return (
		<div className="space-y-3">
			{messages.map((m) => (
				<div key={m.id} className="flex gap-2 items-start">
					<Avatar role={m.role} />
					<div className="flex-1 rounded border p-2">
						<div className="text-[11px] opacity-60 mb-1 flex items-center justify-between">
							<span>{m.role}</span>
							<time>{new Date().toLocaleTimeString()}</time>
						</div>
						<div className="whitespace-pre-wrap">{m.content}</div>
					</div>
				</div>
			))}
		</div>
	);
}
