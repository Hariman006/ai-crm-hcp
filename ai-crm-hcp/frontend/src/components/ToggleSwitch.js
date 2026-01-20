import React from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { setMode } from '../redux/slices/interactionSlice';
import './ToggleSwitch.css';

const ToggleSwitch = () => {
  const dispatch = useDispatch();
  const mode = useSelector(state => state.interactions.mode);

  const handleToggle = (newMode) => {
    dispatch(setMode(newMode));
  };

  return (
    <div className="toggle-switch-container">
      <div className="toggle-switch">
        <button
          className={`toggle-option ${mode === 'form' ? 'active' : ''}`}
          onClick={() => handleToggle('form')}
        >
          📝 Form Mode
        </button>
        <button
          className={`toggle-option ${mode === 'chat' ? 'active' : ''}`}
          onClick={() => handleToggle('chat')}
        >
          💬 Chat Mode
        </button>
      </div>
    </div>
  );
};

export default ToggleSwitch;
