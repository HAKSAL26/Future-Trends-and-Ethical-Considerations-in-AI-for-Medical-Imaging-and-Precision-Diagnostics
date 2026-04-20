const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

class ChatAPI {
  async sendMessage(message, conversationId = null) {
    const response = await fetch(`${API_BASE_URL}/chat`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        message,
        conversation_id: conversationId,
        max_length: 512,
        temperature: 0.7,
      }),
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Failed to get response');
    }

    return response.json();
  }

  async resetConversation(conversationId) {
    const response = await fetch(
      `${API_BASE_URL}/chat/reset?conversation_id=${conversationId}`,
      {
        method: 'POST',
      }
    );

    if (!response.ok) {
      throw new Error('Failed to reset conversation');
    }

    return response.json();
  }

  async getModelInfo() {
    const response = await fetch(`${API_BASE_URL}/model/info`);

    if (!response.ok) {
      throw new Error('Failed to get model info');
    }

    return response.json();
  }

  async checkHealth() {
    const response = await fetch(`${API_BASE_URL}/health`);

    if (!response.ok) {
      throw new Error('API health check failed');
    }

    return response.json();
  }

  async trainModel(datasetPath, epochs = 3, batchSize = 4) {
    const response = await fetch(`${API_BASE_URL}/train`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        dataset_path: datasetPath,
        epochs,
        batch_size: batchSize,
      }),
    });

    if (!response.ok) {
      const error = await response.json();
      throw new Error(error.detail || 'Training failed');
    }

    return response.json();
  }
}

export default new ChatAPI();
