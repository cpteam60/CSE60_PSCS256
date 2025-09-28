import { generateBotResponse } from '../utils/responseGenerator';

export const useConversation = (imageAnalysis) => {
  const generateResponse = (userMessage) => {
    return generateBotResponse(userMessage, imageAnalysis);
  };

  return {
    generateResponse
  };
};