import React, { useState, useEffect } from 'react';
import styles from './Chatbot.module.css'; // Assuming you'll create this CSS module
import useDocusaurusContext from '@docusaurus/useDocusaurusContext'; // Import useDocusaurusContext

interface ChatMessage {
  id: string;
  text: string;
  sender: 'user' | 'bot';
  sourceReferences?: string[];
}

const Chatbot: React.FC = () => {
  const { siteConfig } = useDocusaurusContext(); // Get siteConfig
  const API_BASE_URL = siteConfig.themeConfig?.apiUrl || 'http://localhost:8000'; // Use apiUrl from themeConfig

  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState<string>('');
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [selectedText, setSelectedText] = useState<string>('');

  useEffect(() => {
    const handleTextSelection = () => {
      const selection = window.getSelection();
      if (selection && selection.toString().length > 0) {
        setSelectedText(selection.toString());
      } else {
        setSelectedText('');
      }
    };

    document.addEventListener('mouseup', handleTextSelection);
    return () => {
      document.removeEventListener('mouseup', handleTextSelection);
    };
  }, []);

  const handleSendMessage = async (context_text?: string) => {
    const messageToSend = input.trim();
    if (messageToSend === '' && !context_text) return;

    const userMessage: ChatMessage = { id: Date.now().toString(), text: messageToSend, sender: 'user' };
    setMessages((prevMessages) => [...prevMessages, userMessage]);
    setInput('');
    setIsLoading(true);

    try {
      const body = {
        query_text: messageToSend,
        context_text: context_text || undefined, // Only send if it has a value
      };

      const response = await fetch(`${API_BASE_URL}/query`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(body),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      const botMessage: ChatMessage = { 
        id: data.response_id || Date.now().toString(), 
        text: data.response_text, 
        sender: 'bot',
        sourceReferences: data.source_references || [],
      };
      setMessages((prevMessages) => [...prevMessages, botMessage]);
    } catch (error) {
      console.error('Error sending message to chatbot:', error);
      setMessages((prevMessages) => [
        ...prevMessages,
        { id: Date.now().toString(), text: 'Error: Could not get a response. Please try again.', sender: 'bot' },
      ]);
    } finally {
      setIsLoading(false);
      setSelectedText(''); // Clear selected text after sending
    }
  };

  return (
    <div className={styles.chatbotContainer}>
      <div className={styles.messagesContainer}>
        {messages.map((msg) => (
          <div key={msg.id} className={`${styles.message} ${styles[msg.sender]}`}>
            <p>{msg.text}</p>
            {msg.sender === 'bot' && msg.sourceReferences && msg.sourceReferences.length > 0 && (
              <div className={styles.sourceReferences}>
                <strong>Sources:</strong>
                <ul>
                  {msg.sourceReferences.map((src, index) => (
                    <li key={index}><a href={src} target="_blank" rel="noopener noreferrer">{src}</a></li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        ))}
        {isLoading && (
          <div className={`${styles.message} ${styles.bot}`}>
            <p>Thinking...</p>
          </div>
        )}
      </div>
      {selectedText && (
        <div className={styles.selectedTextContainer}>
          <p>Selected text: "{selectedText}"</p>
          <button onClick={() => handleSendMessage(selectedText)} disabled={isLoading}>
            Ask about selected text
          </button>
        </div>
      )}
      <div className={styles.inputContainer}>
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => {
            if (e.key === 'Enter' && !isLoading) {
              handleSendMessage();
            }
          }}
          placeholder="Ask me about the textbook..."
          disabled={isLoading}
        />
        <button onClick={() => handleSendMessage()} disabled={isLoading}>
          Send
        </button>
      </div>
    </div>
  );
};

export default Chatbot;
