import React, { useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { fetchInteractions } from '../redux/slices/interactionSlice';
import './InteractionList.css';

const InteractionList = () => {
  const dispatch = useDispatch();
  const { list, loading } = useSelector(state => state.interactions);

  useEffect(() => {
    dispatch(fetchInteractions());
  }, [dispatch]);

  if (loading) {
    return (
      <div className="interaction-list">
        <h2>Recent Interactions</h2>
        <div className="loading">Loading interactions...</div>
      </div>
    );
  }

  return (
    <div className="interaction-list">
      <h2>Recent Interactions</h2>
      
      {list.length === 0 ? (
        <div className="empty-state">
          <div className="empty-icon">📋</div>
          <p>No interactions logged yet</p>
          <p className="empty-hint">Use the form or chat above to log your first interaction</p>
        </div>
      ) : (
        <div className="interactions-grid">
          {list.slice(0, 10).map((interaction) => (
            <div key={interaction.id} className="interaction-card">
              <div className="interaction-header">
                <h3>{interaction.hcp_name}</h3>
                <span className={`interaction-type ${interaction.interaction_type.toLowerCase()}`}>
                  {interaction.interaction_type}
                </span>
              </div>
              
              <div className="interaction-meta">
                <span className="meta-item">
                  📅 {new Date(interaction.interaction_date).toLocaleDateString()}
                </span>
                {interaction.products_discussed && interaction.products_discussed.length > 0 && (
                  <span className="meta-item">
                    💊 {interaction.products_discussed.join(', ')}
                  </span>
                )}
              </div>
              
              <p className="interaction-notes">
                {interaction.notes.length > 150 
                  ? `${interaction.notes.substring(0, 150)}...` 
                  : interaction.notes
                }
              </p>
              
              {interaction.sentiment && (
                <div className="interaction-footer">
                  <span className={`sentiment ${interaction.sentiment.toLowerCase()}`}>
                    {interaction.sentiment === 'Positive' && '😊'}
                    {interaction.sentiment === 'Neutral' && '😐'}
                    {interaction.sentiment === 'Negative' && '😟'}
                    {' '}{interaction.sentiment}
                  </span>
                </div>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default InteractionList;
