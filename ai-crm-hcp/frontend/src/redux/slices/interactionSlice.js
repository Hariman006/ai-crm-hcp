import { createSlice, createAsyncThunk } from '@reduxjs/toolkit';
import axios from 'axios';

const API_URL = 'http://localhost:8000/api';

// Async thunks
export const fetchInteractions = createAsyncThunk(
  'interactions/fetchInteractions',
  async () => {
    const response = await axios.get(`${API_URL}/interactions`);
    return response.data;
  }
);

export const createInteraction = createAsyncThunk(
  'interactions/createInteraction',
  async (interactionData) => {
    const response = await axios.post(`${API_URL}/interactions`, interactionData);
    return response.data;
  }
);

export const updateInteraction = createAsyncThunk(
  'interactions/updateInteraction',
  async ({ id, data }) => {
    const response = await axios.put(`${API_URL}/interactions/${id}`, data);
    return response.data;
  }
);

export const sendChatMessage = createAsyncThunk(
  'interactions/sendChatMessage',
  async ({ message, conversationId }) => {
    const response = await axios.post(`${API_URL}/chat`, {
      message,
      conversation_id: conversationId
    });
    return response.data;
  }
);

const interactionSlice = createSlice({
  name: 'interactions',
  initialState: {
    list: [],
    currentInteraction: null,
    chatMessages: [],
    conversationId: null,
    loading: false,
    error: null,
    mode: 'form', // 'form' or 'chat'
  },
  reducers: {
    setMode: (state, action) => {
      state.mode = action.payload;
    },
    clearChatMessages: (state) => {
      state.chatMessages = [];
      state.conversationId = null;
    },
    addChatMessage: (state, action) => {
      state.chatMessages.push(action.payload);
    },
    setCurrentInteraction: (state, action) => {
      state.currentInteraction = action.payload;
    },
  },
  extraReducers: (builder) => {
    builder
      // Fetch interactions
      .addCase(fetchInteractions.pending, (state) => {
        state.loading = true;
      })
      .addCase(fetchInteractions.fulfilled, (state, action) => {
        state.loading = false;
        state.list = action.payload;
      })
      .addCase(fetchInteractions.rejected, (state, action) => {
        state.loading = false;
        state.error = action.error.message;
      })
      // Create interaction
      .addCase(createInteraction.pending, (state) => {
        state.loading = true;
      })
      .addCase(createInteraction.fulfilled, (state, action) => {
        state.loading = false;
        state.list.unshift(action.payload);
      })
      .addCase(createInteraction.rejected, (state, action) => {
        state.loading = false;
        state.error = action.error.message;
      })
      // Update interaction
      .addCase(updateInteraction.fulfilled, (state, action) => {
        const index = state.list.findIndex(i => i.id === action.payload.id);
        if (index !== -1) {
          state.list[index] = action.payload;
        }
      })
      // Chat message
      .addCase(sendChatMessage.pending, (state) => {
        state.loading = true;
      })
      .addCase(sendChatMessage.fulfilled, (state, action) => {
        state.loading = false;
        state.conversationId = action.payload.conversation_id;
        state.chatMessages.push({
          role: 'assistant',
          content: action.payload.response,
          timestamp: new Date().toISOString()
        });
      })
      .addCase(sendChatMessage.rejected, (state, action) => {
        state.loading = false;
        state.error = action.error.message;
      });
  },
});

export const { setMode, clearChatMessages, addChatMessage, setCurrentInteraction } = interactionSlice.actions;
export default interactionSlice.reducer;
