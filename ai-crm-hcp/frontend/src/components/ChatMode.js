import React, { useState, useRef, useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { sendChatMessage, addChatMessage } from '../redux/slices/interactionSlice';
import './ChatMode.css';

const ChatMode = () => {
  const dispatch = useDispatch();
  const { chatMessages, conversationId, loading } = useSelector(state => state.interactions);
  const [inputMessage, setInputMessage] = useState('');
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [chatMessages]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!inputMessage.trim()) return;

    // Add user message to chat
    const userMessage = {
      role: 'user',
      content: inputMessage,
      timestamp: new Date().toISOString()
    };
    
    dispatch(addChatMessage(userMessage));
    setInputMessage('');

    // Send to backend
    try {
      await dispatch(sendChatMessage({
        message: inputMessage,
        conversationId: conversationId
      })).unwrap();
    } catch (error) {
      console.error('Error sending message:', error);
    }
  };

  const quickActions = [
    "Log my visit with Dr. Smith today",
    "Show me all interactions this week",
    "Get profile for Dr. Johnson",
    "Search interactions about Product X"
  ];

  const handleQuickAction = (action) => {
    setInputMessage(action);
  };

  return (
    <div className="chat-mode">
      <div className="chat-header">
        <h2>💬 AI Assistant</h2>
        <p>Chat naturally to log interactions, search records, or get HCP information</p>
      </div>

      <div className="chat-container">
        {chatMessages.length === 0 ? (
          <div className="chat-welcome">
            <div className="welcome-icon">🤖</div>
            <h3>Welcome to AI-Powered Interaction Logging</h3>
            <p>I can help you with:</p>
            <ul>
              <li>📝 Logging new HCP interactions</li>
              <li>✏️ Editing existing interactions</li>
              <li>🔍 Searching past interactions</li>
              <li>👤 Getting HCP profiles</li>
              <li>📊 Generating interaction summaries</li>
            </ul>
            <p className="welcome-hint">Try one of these quick actions:</p>
            <div className="quick-actions">
              {quickActions.map((action, index) => (
                <button
                  key={index}
                  className="quick-action-btn"
                  onClick={() => handleQuickAction(action)}
                >
                  {action}
                </button>
              ))}
            </div>
          </div>
        ) : (
          <div className="messages-container">
            {chatMessages.map((message, index) => (
              <div key={index} className={`message ${message.role}`}>
                <div className="message-avatar">
                  {message.role === 'user' ? '👤' : '🤖'}
                </div>
                <div className="message-content">
                  <div className="message-text">{message.content}</div>
                  <div className="message-time">
                    {new Date(message.timestamp).toLocaleTimeString()}
                  </div>
                </div>
              </div>
            ))}
            {loading && (
              <div className="message assistant">
                <div className="message-avatar">🤖</div>
                <div className="message-content">
                  <div className="typing-indicator">
                    <span></span>
                    <span></span>
                    <span></span>
                  </div>
                </div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>
        )}
      </div>

      <form onSubmit={handleSubmit} className="chat-input-container">
        <input
          type="text"
          value={inputMessage}
          onChange={(e) => setInputMessage(e.target.value)}
          placeholder="Type your message... (e.g., 'Log my visit with Dr. Smith')"
          className="chat-input"
          disabled={loading}
        />
        <button type="submit" className="send-button" disabled={loading || !inputMessage.trim()}>
          <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
            <path d="M2 10L18 2L10 18L8 11L2 10Z" fill="currentColor"/>
          </svg>
        </button>
      </form>
    </div>
  );
};

export default ChatMode;
