"use client";

import { Providers } from "@/app/providers";
import { Composer } from "@/components/chat/Composer";
import { ConversationList } from "@/components/chat/ConversationList";
import { MessageSection } from "@/components/chat/MessageSection";

export default function Home() {
  return (
    <Providers>
      <div className="mx-auto max-w-6xl grid grid-cols-1 sm:grid-cols-[16rem_1fr] gap-0 min-h-screen">
        <ConversationList />
        <div className="p-4 space-y-4 flex flex-col">
          <h1 className="text-xl font-semibold">AI Vision Chat Assistant</h1>
          <div className="flex-1 flex flex-col">
            <MessageSection />
            <Composer />
          </div>
        </div>
      </div>
    </Providers>
  );
}
