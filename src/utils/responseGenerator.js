export const generateBotResponse = (userMessage, imageAnalysis) => {
  const message = userMessage.toLowerCase();
  
  if (!imageAnalysis) {
    return "Please upload an image first so I can analyze it and answer your questions!";
  }

  // Contextual responses based on the analyzed image
  if (message.includes('what') && (message.includes('see') || message.includes('object'))) {
    return `I can see ${imageAnalysis.objects.length} main objects: ${imageAnalysis.objects.map(obj => obj.name).join(', ')}. The scene appears to be a ${imageAnalysis.scene}.`;
  }
  
  if (message.includes('person') || message.includes('people')) {
    const people = imageAnalysis.objects.filter(obj => obj.name === 'person');
    return people.length > 0 
      ? `Yes, I can see ${people.length} person(s) in the image with ${Math.round(people[0].confidence * 100)}% confidence.`
      : "I don't see any people in this image.";
  }
  
  if (message.includes('car') || message.includes('vehicle')) {
    const vehicles = imageAnalysis.objects.filter(obj => ['car', 'truck', 'bus', 'motorcycle'].includes(obj.name));
    return vehicles.length > 0 
      ? `I can identify ${vehicles.length} vehicle(s) in the image: ${vehicles.map(v => v.name).join(', ')}.`
      : "I don't see any vehicles in this image.";
  }
  
  if (message.includes('color')) {
    return `The main colors I can identify in this image are: ${imageAnalysis.colors.join(', ')}.`;
  }
  
  if (message.includes('describe') || message.includes('description')) {
    return imageAnalysis.description;
  }
  
  if (message.includes('count') || message.includes('how many')) {
    return `I can count ${imageAnalysis.objects.length} main objects in total. Would you like me to break this down by object type?`;
  }
  
  if (message.includes('confidence') || message.includes('accuracy')) {
    const avgConfidence = imageAnalysis.objects.reduce((sum, obj) => sum + obj.confidence, 0) / imageAnalysis.objects.length;
    return `The average confidence of my detections is ${Math.round(avgConfidence * 100)}%. Individual object confidences: ${imageAnalysis.objects.map(obj => `${obj.name} (${Math.round(obj.confidence * 100)}%)`).join(', ')}.`;
  }
  
  if (message.includes('scene') || message.includes('environment')) {
    return `This appears to be a ${imageAnalysis.scene}. The overall scene classification was determined based on the combination of objects and visual features I detected.`;
  }
  
  // Default responses
  const responses = [
    "That's an interesting question! Based on my analysis of the image, I can provide more specific details if you ask about particular objects or aspects.",
    "I've analyzed the image and can answer questions about the objects, people, colors, or scene. What would you like to know more about?",
    "From what I can see in the image, there are several elements I can discuss. Could you be more specific about what you'd like to know?"
  ];
  
  return responses[Math.floor(Math.random() * responses.length)];
};