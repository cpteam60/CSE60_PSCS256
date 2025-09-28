// Mock AI responses for demonstration purposes
export const simulateObjectDetection = (imageFile) => {
  // Different mock results based on image name or random selection
  const mockScenarios = [
    {
      objects: [
        { name: 'person', confidence: 0.95, bbox: [100, 50, 200, 300] },
        { name: 'car', confidence: 0.87, bbox: [250, 150, 400, 250] },
        { name: 'building', confidence: 0.92, bbox: [50, 20, 500, 200] }
      ],
      scene: 'urban street',
      colors: ['blue', 'gray', 'white', 'red'],
      description: 'This image appears to show an urban street scene with a person walking near cars and buildings. The lighting suggests it was taken during daytime.'
    },
    {
      objects: [
        { name: 'dog', confidence: 0.98, bbox: [150, 100, 350, 400] },
        { name: 'person', confidence: 0.89, bbox: [400, 80, 500, 450] },
        { name: 'tree', confidence: 0.85, bbox: [50, 0, 200, 300] }
      ],
      scene: 'park',
      colors: ['green', 'brown', 'blue', 'white'],
      description: 'This image shows a park scene with a person and their dog. There are trees in the background creating a natural, outdoor environment.'
    },
    {
      objects: [
        { name: 'laptop', confidence: 0.94, bbox: [200, 150, 450, 300] },
        { name: 'coffee cup', confidence: 0.88, bbox: [500, 200, 550, 280] },
        { name: 'book', confidence: 0.82, bbox: [100, 250, 180, 320] }
      ],
      scene: 'office workspace',
      colors: ['silver', 'white', 'brown', 'black'],
      description: 'This appears to be a workspace or office environment with a laptop, coffee cup, and books, suggesting a productive work setting.'
    }
  ];

  // Return random scenario for demo purposes
  const randomScenario = mockScenarios[Math.floor(Math.random() * mockScenarios.length)];
  
  return {
    ...randomScenario,
    confidence: 0.91,
    processingTime: '1.8s',
    model: 'YOLOv8-Demo',
    timestamp: new Date().toISOString()
  };
};

export const simulateSceneUnderstanding = (objects) => {
  // Generate scene description based on detected objects
  const objectNames = objects.map(obj => obj.name);
  
  if (objectNames.includes('car') && objectNames.includes('building')) {
    return 'urban environment';
  } else if (objectNames.includes('tree') && objectNames.includes('dog')) {
    return 'outdoor park';
  } else if (objectNames.includes('laptop') || objectNames.includes('computer')) {
    return 'workspace';
  } else {
    return 'indoor scene';
  }
};