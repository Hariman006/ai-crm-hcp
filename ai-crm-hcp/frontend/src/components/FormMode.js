import React, { useState } from 'react';
import { useDispatch } from 'react-redux';
import { createInteraction } from '../redux/slices/interactionSlice';
import './FormMode.css';

const FormMode = () => {
  const dispatch = useDispatch();
  const [formData, setFormData] = useState({
    hcp_id: '',
    hcp_name: '',
    interaction_date: new Date().toISOString().split('T')[0],
    interaction_type: 'Visit',
    products_discussed: '',
    notes: '',
  });

  const [submitStatus, setSubmitStatus] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    try {
      const submissionData = {
        ...formData,
        hcp_id: parseInt(formData.hcp_id),
        interaction_date: new Date(formData.interaction_date).toISOString(),
        products_discussed: formData.products_discussed.split(',').map(p => p.trim()).filter(p => p),
      };

      await dispatch(createInteraction(submissionData)).unwrap();
      
      setSubmitStatus({ type: 'success', message: 'Interaction logged successfully!' });
      
      // Reset form
      setFormData({
        hcp_id: '',
        hcp_name: '',
        interaction_date: new Date().toISOString().split('T')[0],
        interaction_type: 'Visit',
        products_discussed: '',
        notes: '',
      });

      setTimeout(() => setSubmitStatus(null), 3000);
    } catch (error) {
      setSubmitStatus({ type: 'error', message: 'Failed to log interaction. Please try again.' });
      setTimeout(() => setSubmitStatus(null), 3000);
    }
  };

  return (
    <div className="form-mode">
      <h2 className="form-title">Log HCP Interaction</h2>
      <p className="form-subtitle">Enter interaction details using the structured form below</p>
      
      {submitStatus && (
        <div className={`status-message ${submitStatus.type}`}>
          {submitStatus.message}
        </div>
      )}

      <form onSubmit={handleSubmit} className="interaction-form">
        <div className="form-row">
          <div className="form-group">
            <label htmlFor="hcp_id">HCP ID *</label>
            <input
              type="number"
              id="hcp_id"
              name="hcp_id"
              value={formData.hcp_id}
              onChange={handleChange}
              required
              placeholder="Enter HCP ID"
            />
          </div>

          <div className="form-group">
            <label htmlFor="hcp_name">HCP Name *</label>
            <input
              type="text"
              id="hcp_name"
              name="hcp_name"
              value={formData.hcp_name}
              onChange={handleChange}
              required
              placeholder="Dr. John Smith"
            />
          </div>
        </div>

        <div className="form-row">
          <div className="form-group">
            <label htmlFor="interaction_date">Interaction Date *</label>
            <input
              type="date"
              id="interaction_date"
              name="interaction_date"
              value={formData.interaction_date}
              onChange={handleChange}
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="interaction_type">Interaction Type *</label>
            <select
              id="interaction_type"
              name="interaction_type"
              value={formData.interaction_type}
              onChange={handleChange}
              required
            >
              <option value="Visit">In-Person Visit</option>
              <option value="Call">Phone Call</option>
              <option value="Email">Email</option>
              <option value="Conference">Conference/Event</option>
            </select>
          </div>
        </div>

        <div className="form-group">
          <label htmlFor="products_discussed">Products Discussed</label>
          <input
            type="text"
            id="products_discussed"
            name="products_discussed"
            value={formData.products_discussed}
            onChange={handleChange}
            placeholder="Product A, Product B, Product C (comma-separated)"
          />
        </div>

        <div className="form-group">
          <label htmlFor="notes">Interaction Notes *</label>
          <textarea
            id="notes"
            name="notes"
            value={formData.notes}
            onChange={handleChange}
            required
            rows="6"
            placeholder="Describe the interaction, key discussion points, HCP feedback, action items, etc."
          />
        </div>

        <button type="submit" className="submit-button">
          Log Interaction
        </button>
      </form>
    </div>
  );
};

export default FormMode;
