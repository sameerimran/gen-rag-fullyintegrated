import { useState } from "react";
import { Message } from "@/types/chat";

export default function useChat(model: string) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const sendMessage = async (question: string) => {
    if (!question.trim()) return;

    // Add user message
    const newMessages: Message[] = [
      ...messages,
      {
        id: crypto.randomUUID(),        // ✅ required by Message interface
        role: "user",
        content: question,
        timestamp: new Date(),          // ✅ timestamp set
      },
    ];
    setMessages(newMessages);
    setIsLoading(true);
    setError(null);

    try {
      const res = await fetch("http://127.0.0.1:8000/chat/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question }),
      });

      if (!res.ok) {
        throw new Error("Backend error");
      }

      const data = await res.json();

      // Add assistant response
      setMessages([
        ...newMessages,
        {
          id: crypto.randomUUID(),      // ✅ required by Message interface
          role: "assistant",
          content: data.answer,
          timestamp: new Date(),        // ✅ timestamp set
          isStreaming: false,           // ✅ explicitly false when done
        },
      ]);
    } catch (err: any) {
      console.error(err);
      setError("Failed to get response");
    } finally {
      setIsLoading(false);
    }
  };

  const clearMessages = () => {
    setMessages([]);
  };

  const stopGeneration = () => {
    setIsLoading(false);
  };

  return {
    messages,
    isLoading,
    error,
    sendMessage,
    stopGeneration,
    clearMessages,
  };
}