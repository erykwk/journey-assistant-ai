import { useState, type FormEvent } from 'react';

interface MessageInputProps {
  onSendMessage: (message: string) => Promise<boolean>;
  disabled: boolean;
}

export function MessageInput({ onSendMessage, disabled }: MessageInputProps) {
  const [inputValue, setInputValue] = useState('');

  const handleSubmit = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const text = inputValue.trim();
    if (text && !disabled && (await onSendMessage(text))) {
      setInputValue('');
    }
  };

  return (
    <form onSubmit={handleSubmit} className="p-4 bg-gray-800">
      <div className="flex items-center">
        <input
          type="text"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          disabled={disabled}
          aria-label="Wiadomość"
          className="flex-grow p-2 text-white bg-gray-700 border border-gray-600 rounded-l-md focus:outline-none focus:ring-2 focus:ring-blue-500"
          placeholder="Napisz wiadomość..."
        />
        <button
          type="submit"
          disabled={disabled || !inputValue.trim()}
          className="px-4 py-2 font-bold text-white bg-blue-600 rounded-r-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 disabled:opacity-50"
        >
          Wyślij
        </button>
      </div>
    </form>
  );
}
