"use client";

import { FormEvent, useRef, useState } from "react";
import { useMutation, useQueryClient } from "@tanstack/react-query";
import { analyzeImage, completeChat, addMessage as addMessageApi } from "@/lib/chatService";
import { useChatStore } from "@/store/chat";
import { z } from "zod";
import { t } from "@/i18n/config";

const messageSchema = z.string().min(1).max(4000);

export function Composer() {
	const inputRef = useRef<HTMLInputElement>(null);
	const fileRef = useRef<HTMLInputElement>(null);
	const addLocalMessage = useChatStore((s) => s.addMessage);
	const messages = useChatStore((s) => s.messages);
	const conversationId = useChatStore((s) => s.currentConversationId);
	const [busy, setBusy] = useState(false);
	const [error, setError] = useState<string | null>(null);
	const [previewUrl, setPreviewUrl] = useState<string | null>(null);
	const qc = useQueryClient();

	const chatMutation = useMutation({
		mutationFn: completeChat,
	});

	const imageMutation = useMutation({
		mutationFn: analyzeImage,
	});

	async function onSubmit(e: FormEvent) {
		e.preventDefault();
		setError(null);
		if (!inputRef.current) return;
		const text = inputRef.current.value;
		const parsed = messageSchema.safeParse(text.trim());
		if (!parsed.success) {
			setError(parsed.error.errors[0]?.message || "Invalid input");
			return;
		}
		addLocalMessage({ role: "user", content: parsed.data });
		if (conversationId) {
			await addMessageApi(conversationId, "user", parsed.data);
			await qc.invalidateQueries({ queryKey: ["messages", conversationId] });
		}
		inputRef.current.value = "";
		setBusy(true);
		try {
			const dto = messages
				.concat([{ id: "temp", role: "user", content: parsed.data }])
				.map((m) => ({ role: m.role, content: m.content }));
			const res = await chatMutation.mutateAsync({ messages: dto, conversationId });
			addLocalMessage({ role: "assistant", content: res.reply });
			if (conversationId) {
				await addMessageApi(conversationId, "assistant", res.reply);
				await qc.invalidateQueries({ queryKey: ["messages", conversationId] });
			}
		} finally {
			setBusy(false);
		}
	}

	async function onUploadInternal(file: File) {
		setBusy(true);
		try {
			// Analyze image
			const imageRes = await imageMutation.mutateAsync(file);
			
			// Add user message with image info
			const userMessage = `[Image: ${file.name}] ${imageRes.analysis.caption}`;
			addLocalMessage({ role: "user", content: userMessage });
			
			// Generate AI response with image analysis
			const messagesWithImage = messages.concat([{ id: "temp", role: "user", content: userMessage }]);
			const dto = messagesWithImage.map((m) => ({ role: m.role, content: m.content }));
			
			const chatRes = await chatMutation.mutateAsync({
				messages: dto,
				conversationId,
				imageAnalysis: imageRes.analysis,
			});
			
			addLocalMessage({ role: "assistant", content: chatRes.reply });
			
			if (conversationId) {
				await addMessageApi(conversationId, "user", userMessage);
				await addMessageApi(conversationId, "assistant", chatRes.reply);
				await qc.invalidateQueries({ queryKey: ["messages", conversationId] });
			}
		} finally {
			setBusy(false);
			if (fileRef.current) fileRef.current.value = "";
			setPreviewUrl(null);
		}
	}

	async function onUpload() {
		const file = fileRef.current?.files?.[0];
		if (!file) return;
		await onUploadInternal(file);
	}

	function onDrop(e: React.DragEvent<HTMLDivElement>) {
		e.preventDefault();
		if (!e.dataTransfer.files?.length) return;
		const file = e.dataTransfer.files[0];
		setPreviewUrl(URL.createObjectURL(file));
		void onUploadInternal(file);
	}

	function onDragOver(e: React.DragEvent<HTMLDivElement>) {
		e.preventDefault();
	}

	function onFilePick() {
		const file = fileRef.current?.files?.[0];
		if (file) setPreviewUrl(URL.createObjectURL(file));
	}

	return (
		<form onSubmit={onSubmit} className="flex flex-col gap-2" aria-label="Chat composer">
			{error ? <div role="alert" className="text-red-600 text-sm">{error}</div> : null}
			{previewUrl ? (
				<div className="flex items-center gap-2">
					<img src={previewUrl} alt="preview" className="h-16 w-16 object-cover rounded border" />
					<button type="button" className="text-sm underline" onClick={() => setPreviewUrl(null)}>Remove</button>
				</div>
			) : null}
			<div className="flex gap-2" onDrop={onDrop} onDragOver={onDragOver}>
				<input ref={inputRef} className="flex-1 border rounded px-3 py-2" placeholder={t("inputPlaceholder")} disabled={busy} aria-label={t("inputPlaceholder")} />
				<input ref={fileRef} type="file" accept="image/*" className="hidden" onChange={() => { onFilePick(); void onUpload(); }} aria-label={t("upload")} />
				<button type="button" className="border rounded px-3" onClick={() => fileRef.current?.click()} disabled={busy}>
					{t("upload")}
				</button>
				<button type="submit" className="border rounded px-4" disabled={busy}>
					{t("send")}
				</button>
			</div>
			<p className="text-xs opacity-60">Tip: drag & drop an image anywhere in this area</p>
		</form>
	);
}
