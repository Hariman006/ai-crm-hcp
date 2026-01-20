import React from 'react';
import { useSelector } from 'react-redux';
import ToggleSwitch from './ToggleSwitch';
import FormMode from './FormMode';
import ChatMode from './ChatMode';
import InteractionList from './InteractionList';
import './LogInteractionScreen.css';

const LogInteractionScreen = () => {
  const mode = useSelector(state => state.interactions.mode);

  return (
    <div className="log-interaction-screen">
      <header className="screen-header">
        <div className="header-content">
          <h1>🏥 HCP Interaction Manager</h1>
          <p>AI-Powered Customer Relationship Management for Healthcare Professionals</p>
        </div>
      </header>

      <main className="screen-content">
        <section className="interaction-section">
          <ToggleSwitch />
          
          {mode === 'form' ? <FormMode /> : <ChatMode />}
        </section>

        <section className="list-section">
          <InteractionList />
        </section>
      </main>
    </div>
  );
};

export default LogInteractionScreen;
