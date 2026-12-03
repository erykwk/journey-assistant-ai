import { useRef, useState } from 'react';
import { MessageInput } from './components/MessageInput';
import { MessageList, type Message } from './components/MessageList';

function App() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isSending, setIsSending] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const sendingRef = useRef(false);

  const handleSendMessage = async (text: string): Promise<boolean> => {
    if (sendingRef.current) return false;
    sendingRef.current = true;
    setIsSending(true);
    setError(null);

    const newMessage: Message = {
      id: messages.length + 1,
      text,
      sender: 'user',
    };
    const conversation = [...messages, newMessage];
    setMessages(conversation);

    try {
      const response = await fetch('/api/v1/agent/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          messages: conversation.map((message) => ({
            role: message.sender,
            content: message.text,
          })),
        }),
      });

      if (!response.ok) {
        throw new Error(`Serwer zwrócił błąd HTTP ${response.status}.`);
      }

      const data: unknown = await response.json();
      if (
        typeof data !== 'object' ||
        data === null ||
        !('response' in data) ||
        typeof data.response !== 'object' ||
        data.response === null ||
        !('role' in data.response) ||
        data.response.role !== 'assistant' ||
        !('content' in data.response) ||
        typeof data.response.content !== 'string' ||
        !data.response.content.trim()
      ) {
        throw new Error('Serwer zwrócił nieprawidłową odpowiedź.');
      }

      setMessages([
        ...conversation,
        {
          id: newMessage.id + 1,
          text: data.response.content,
          sender: 'assistant',
        },
      ]);
      return true;
    } catch (cause) {
      setMessages(messages);
      let message = 'Nie udało się połączyć z serwerem. Spróbuj ponownie.';
      if (cause instanceof SyntaxError) {
        message = 'Serwer zwrócił nieprawidłową odpowiedź.';
      } else if (cause instanceof Error && !(cause instanceof TypeError)) {
        message = cause.message;
      }
      setError(message);
      return false;
    } finally {
      sendingRef.current = false;
      setIsSending(false);
    }
  };

  return (
    <div className="flex flex-col h-screen bg-gray-900 text-white">
      <header className="p-4 bg-gray-800 border-b border-gray-700">
        <h1 className="text-2xl font-bold text-center">Travel Agent Planner</h1>
      </header>
      <MessageList messages={messages} />
      {isSending && (
        <p role="status" className="px-4 py-2 text-gray-300">
          Asystent przygotowuje odpowiedź...
        </p>
      )}
      {error && (
        <p role="alert" className="px-4 py-2 text-red-300">
          {error}
        </p>
      )}
      <MessageInput onSendMessage={handleSendMessage} disabled={isSending} />
    </div>
  );
}

export default App;
