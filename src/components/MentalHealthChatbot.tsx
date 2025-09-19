import { useState, useEffect, useRef } from 'react';

interface Message {
  id: number;
  text: string;
  sender: 'user' | 'bot';
  timestamp: string;
  sentiment?: {
    sentiment: string;
    risk_level: string;
    polarity: number;
  };
}

interface ChatbotProps {
  apiUrl?: string;
  userId?: string;
  position?: 'bottom-right' | 'bottom-left' | 'embedded';
}

const MentalHealthChatbot = ({ 
  apiUrl = 'http://127.0.0.1:5000', 
  userId = 'anonymous',
  position = 'bottom-right'
}: ChatbotProps) => {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState<Message[]>([
    {
      id: 1,
      text: "Hi! I'm here to support you with any mental health concerns or questions you might have. How are you feeling today?",
      sender: 'bot',
      timestamp: new Date().toLocaleTimeString()
    }
  ]);
  const [inputText, setInputText] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const sendMessage = async () => {
    if (!inputText.trim() || isLoading) return;

    const userMessage: Message = {
      id: messages.length + 1,
      text: inputText,
      sender: 'user',
      timestamp: new Date().toLocaleTimeString()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputText('');
    setIsLoading(true);
    setError('');

    try {
      const response = await fetch(`${apiUrl}/chatbot`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message: inputText,
          user_id: userId
        }),
      });

      if (!response.ok) {
        throw new Error('Failed to get response from chatbot');
      }

      const data = await response.json();

      const botMessage: Message = {
        id: messages.length + 2,
        text: data.bot_response,
        sender: 'bot',
        timestamp: new Date().toLocaleTimeString(),
        sentiment: data.sentiment_analysis
      };

      setMessages(prev => [...prev, botMessage]);

      // Show crisis alert if needed
      if (data.crisis_alert) {
        const crisisMessage: Message = {
          id: messages.length + 3,
          text: `🚨 ${data.crisis_alert.message}\n\nImmediate Resources:\n${data.crisis_alert.resources.join('\n')}`,
          sender: 'bot',
          timestamp: new Date().toLocaleTimeString()
        };
        setMessages(prev => [...prev, crisisMessage]);
      }

    } catch (err) {
      setError('Sorry, I\'m having trouble connecting right now. Please try again.');
      console.error('Chatbot error:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  const getSentimentColor = (sentiment?: string) => {
    switch (sentiment?.toLowerCase()) {
      case 'positive': return '#4ade80';
      case 'negative': return '#f87171';
      case 'neutral': return '#64748b';
      default: return '#64748b';
    }
  };

  const getRiskColor = (riskLevel?: string) => {
    switch (riskLevel?.toLowerCase()) {
      case 'high': return '#dc2626';
      case 'medium': return '#ea580c';
      case 'low': return '#16a34a';
      default: return '#64748b';
    }
  };

  const chatbotStyles = {
    container: {
      position: position === 'embedded' ? 'relative' : 'fixed' as 'fixed',
      bottom: position === 'embedded' ? 'auto' : '20px',
      right: position === 'bottom-right' ? '20px' : 'auto',
      left: position === 'bottom-left' ? '20px' : 'auto',
      width: position === 'embedded' ? '100%' : '350px',
      height: position === 'embedded' ? '500px' : isOpen ? '500px' : '60px',
      backgroundColor: 'white',
      borderRadius: '12px',
      boxShadow: '0 4px 12px rgba(0, 0, 0, 0.15)',
      zIndex: 1000,
      fontFamily: 'system-ui, -apple-system, sans-serif',
      transition: 'height 0.3s ease',
      overflow: 'hidden',
      border: '1px solid #e5e7eb'
    } as React.CSSProperties,
    
    header: {
      backgroundColor: '#3b82f6',
      color: 'white',
      padding: '12px 16px',
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'center',
      cursor: position === 'embedded' ? 'default' : 'pointer'
    } as React.CSSProperties,

    messagesContainer: {
      height: '380px',
      overflowY: 'auto' as 'auto',
      padding: '16px',
      backgroundColor: '#f9fafb'
    } as React.CSSProperties,

    message: {
      marginBottom: '12px',
      maxWidth: '80%'
    } as React.CSSProperties,

    userMessage: {
      marginLeft: 'auto',
      backgroundColor: '#3b82f6',
      color: 'white',
      padding: '8px 12px',
      borderRadius: '12px 12px 4px 12px',
      wordWrap: 'break-word' as 'break-word'
    } as React.CSSProperties,

    botMessage: {
      backgroundColor: 'white',
      color: '#374151',
      padding: '8px 12px',
      borderRadius: '12px 12px 12px 4px',
      border: '1px solid #e5e7eb',
      wordWrap: 'break-word' as 'break-word'
    } as React.CSSProperties,

    inputContainer: {
      padding: '12px 16px',
      borderTop: '1px solid #e5e7eb',
      backgroundColor: 'white'
    } as React.CSSProperties,

    input: {
      width: '100%',
      padding: '8px 12px',
      border: '1px solid #d1d5db',
      borderRadius: '20px',
      outline: 'none',
      fontSize: '14px',
      resize: 'none' as 'none'
    } as React.CSSProperties,

    timestamp: {
      fontSize: '10px',
      color: '#6b7280',
      marginTop: '4px'
    } as React.CSSProperties,

    sentimentBadge: {
      display: 'inline-block',
      padding: '2px 6px',
      borderRadius: '8px',
      fontSize: '10px',
      fontWeight: 'bold',
      marginTop: '4px',
      marginRight: '4px'
    } as React.CSSProperties,

    loadingDots: {
      display: 'flex',
      alignItems: 'center',
      gap: '4px',
      padding: '8px 12px'
    } as React.CSSProperties
  };

  if (position !== 'embedded' && !isOpen) {
    return (
      <div style={chatbotStyles.container}>
        <div style={chatbotStyles.header} onClick={() => setIsOpen(true)}>
          <span>💬 Mental Health Support</span>
          <span style={{ fontSize: '20px' }}>+</span>
        </div>
      </div>
    );
  }

  return (
    <div style={chatbotStyles.container}>
      <div 
        style={chatbotStyles.header} 
        onClick={position === 'embedded' ? undefined : () => setIsOpen(false)}
      >
        <span>💚 Mental Health Support</span>
        {position !== 'embedded' && (
          <span style={{ fontSize: '20px', cursor: 'pointer' }}>×</span>
        )}
      </div>

      <div style={chatbotStyles.messagesContainer}>
        {messages.map((message) => (
          <div key={message.id} style={chatbotStyles.message}>
            <div
              style={{
                ...chatbotStyles.message,
                ...(message.sender === 'user' ? chatbotStyles.userMessage : chatbotStyles.botMessage)
              }}
            >
              {message.text}
              <div style={chatbotStyles.timestamp}>
                {message.timestamp}
                {message.sentiment && (
                  <div style={{ marginTop: '4px' }}>
                    <span 
                      style={{
                        ...chatbotStyles.sentimentBadge,
                        backgroundColor: getSentimentColor(message.sentiment.sentiment),
                        color: 'white'
                      }}
                    >
                      {message.sentiment.sentiment}
                    </span>
                    <span 
                      style={{
                        ...chatbotStyles.sentimentBadge,
                        backgroundColor: getRiskColor(message.sentiment.risk_level),
                        color: 'white'
                      }}
                    >
                      Risk: {message.sentiment.risk_level}
                    </span>
                  </div>
                )}
              </div>
            </div>
          </div>
        ))}

        {isLoading && (
          <div style={chatbotStyles.message}>
            <div style={chatbotStyles.botMessage}>
              <div style={chatbotStyles.loadingDots}>
                <span>Thinking</span>
                <div className="loading-dots">
                  <span>.</span><span>.</span><span>.</span>
                </div>
              </div>
            </div>
          </div>
        )}

        {error && (
          <div style={chatbotStyles.message}>
            <div style={{...chatbotStyles.botMessage, borderColor: '#f87171', backgroundColor: '#fef2f2'}}>
              {error}
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      <div style={chatbotStyles.inputContainer}>
        <textarea
          style={chatbotStyles.input}
          placeholder="Share what's on your mind..."
          value={inputText}
          onChange={(e) => setInputText(e.target.value)}
          onKeyPress={handleKeyPress}
          disabled={isLoading}
          rows={1}
        />
      </div>

      <style>{`
        .loading-dots span {
          animation: loading 1.5s infinite;
        }
        .loading-dots span:nth-child(2) {
          animation-delay: 0.2s;
        }
        .loading-dots span:nth-child(3) {
          animation-delay: 0.4s;
        }
        @keyframes loading {
          0%, 60%, 100% { opacity: 0; }
          30% { opacity: 1; }
        }
      `}</style>
    </div>
  );
};

export default MentalHealthChatbot;