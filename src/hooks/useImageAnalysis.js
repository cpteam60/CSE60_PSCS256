import { useState } from 'react';
import { simulateObjectDetection } from '../utils/mockAI';

export const useImageAnalysis = () => {
  const [imageAnalysis, setImageAnalysis] = useState(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);

  const analyzeImage = (imageFile, callback) => {
    setIsAnalyzing(true);
    
    // Simulate AI processing time
    setTimeout(() => {
      const analysis = simulateObjectDetection(imageFile);
      setImageAnalysis(analysis);
      setIsAnalyzing(false);
      
      if (callback) {
        callback(analysis);
      }
    }, 2000);
  };

  const resetAnalysis = () => {
    setImageAnalysis(null);
  };

  return {
    imageAnalysis,
    isAnalyzing,
    analyzeImage,
    resetAnalysis
  };
};