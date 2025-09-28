import React, { useState, useRef, useEffect } from 'react';
import { Camera, Upload, Send, Bot, User, ImageIcon, Zap, Brain, MessageSquare } from 'lucide-react';
import { useImageAnalysis } from '../hooks/useImageAnalysis';
import { useConversation } from '../hooks/useConversation';

const ImageRecognitionChatbot = () => {
  const [messages, setMessages] = useState([
    {
      id: 1,
      type: 'bot',
      text: 'Hello! I\'m your AI Image Recognition Assistant. Upload an image or take a photo, and I\'ll analyze it and answer your questions about what I see.',
      timestamp: new Date().toLocaleTimeString()
    }
  ]);
  const [inputText, setInputText] = useState('');
  const [selectedImage, setSelectedImage] = useState(null);
  const [isTyping, setIsTyping] = useState(false);
  const fileInputRef = useRef(null);
  const messagesEndRef = useRef(null);

  const { imageAnalysis, isAnalyzing, analyzeImage } = useImageAnalysis();
  const { generateResponse } = useConversation(imageAnalysis);

  const handleImageUpload = (event) => {
    const file = event.target.files[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (e) => {
        const imageUrl = e.target.result;
        setSelectedImage(imageUrl);
        
        // Add user message with image
        const imageMessage = {
          id: Date.now(),
          type: 'user',
          text: 'I\'ve uploaded an image for analysis.',
          image: imageUrl,
          timestamp: new Date().toLocaleTimeString()
        };
        
        setMessages(prev => [...prev, imageMessage]);
        analyzeImage(file, (result) => {
          const analysisMessage = {
            id: Date.now(),
            type: 'bot',
            text: `I've analyzed your image! I can see: ${result.objects.map(obj => 
              `${obj.name} (${Math.round(obj.confidence * 100)}% confidence)`
            ).join(', ')}. ${result.description} Feel free to ask me questions about what I see!`,
            timestamp: new Date().toLocaleTimeString(),
            hasImage: true
          };
          setMessages(prev => [...prev, analysisMessage]);
        });
      };
      reader.readAsDataURL(file);
    }
  };

  const handleSendMessage = () => {
    if (!inputText.trim()) return;

    const userMessage = {
      id: Date.now(),
      type: 'user',
      text: inputText,
      timestamp: new Date().toLocaleTimeString()
    };

    setMessages(prev => [...prev, userMessage]);
    const currentInput = inputText;
    setInputText('');
    setIsTyping(true);

    // Simulate bot typing and response
    setTimeout(() => {
      setIsTyping(false);
      const botResponse = {
        id: Date.now() + 1,
        type: 'bot',
        text: generateResponse(currentInput),
        timestamp: new Date().toLocaleTimeString()
      };
      setMessages(prev => [...prev, botResponse]);
    }, 1500);
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isTyping]);

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50">
      {/* Header */}
      <div className="bg-white shadow-lg border-b-2 border-blue-100">
        <div className="max-w-4xl mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-600 rounded-xl">
                <Brain className="w-8 h-8 text-white" />
              </div>
              <div>
                <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                  AI Vision Chat Assistant
                </h1>
                <p className="text-sm text-gray-500">Advanced Image Recognition & Conversational AI</p>
              </div>
            </div>
            <div className="text-right">
              <div className="text-sm font-semibold text-blue-600"> Demo</div>
              <div className="text-xs text-gray-500">BEL - SDG 4 Quality Education</div>
            </div>
          </div>
        </div>
      </div>

      {/* Main Container */}
      <div className="max-w-4xl mx-auto p-6">
        {/* Feature Cards */}
        <div className="grid md:grid-cols-3 gap-4 mb-6">
          <div className="bg-white rounded-xl p-4 shadow-md border border-blue-100">
            <div className="flex items-center space-x-2 mb-2">
              <ImageIcon className="w-5 h-5 text-blue-500" />
              <span className="font-semibold text-gray-800">Image Recognition</span>
            </div>
            <p className="text-sm text-gray-600">Advanced object detection using deep learning models</p>
          </div>
          <div className="bg-white rounded-xl p-4 shadow-md border border-purple-100">
            <div className="flex items-center space-x-2 mb-2">
              <MessageSquare className="w-5 h-5 text-purple-500" />
              <span className="font-semibold text-gray-800">Natural Language</span>
            </div>
            <p className="text-sm text-gray-600">Conversational AI with contextual understanding</p>
          </div>
          <div className="bg-white rounded-xl p-4 shadow-md border border-green-100">
            <div className="flex items-center space-x-2 mb-2">
              <Zap className="w-5 h-5 text-green-500" />
              <span className="font-semibold text-gray-800">Real-time Analysis</span>
            </div>
            <p className="text-sm text-gray-600">Instant image processing and intelligent responses</p>
          </div>
        </div>

        {/* Chat Interface */}
        <div className="bg-white rounded-2xl shadow-xl border border-gray-100 overflow-hidden">
          {/* Chat Messages */}
          <div className="h-96 overflow-y-auto p-6 bg-gradient-to-b from-gray-50 to-white">
            {messages.map((message) => (
              <div
                key={message.id}
                className={`mb-4 flex ${message.type === 'user' ? 'justify-end' : 'justify-start'} fade-in`}
              >
                <div className={`flex max-w-xs lg:max-w-md ${message.type === 'user' ? 'flex-row-reverse' : 'flex-row'}`}>
                  <div className={`p-2 rounded-full ${message.type === 'user' ? 'bg-blue-500 ml-2' : 'bg-gray-400 mr-2'}`}>
                    {message.type === 'user' ? (
                      <User className="w-5 h-5 text-white" />
                    ) : (
                      <Bot className="w-5 h-5 text-white" />
                    )}
                  </div>
                  <div className="flex flex-col">
                    {message.image && (
                      <img 
                        src={message.image} 
                        alt="Uploaded" 
                        className="max-w-48 h-auto rounded-lg mb-2 shadow-md hover:shadow-lg transition-shadow duration-200"
                      />
                    )}
                    <div
                      className={`px-4 py-3 rounded-2xl ${
                        message.type === 'user'
                          ? 'bg-gradient-to-r from-blue-500 to-blue-600 text-white'
                          : 'bg-white shadow-md border border-gray-200 text-gray-800'
                      }`}
                    >
                      <p className="text-sm leading-relaxed">{message.text}</p>
                      <p className={`text-xs mt-1 ${message.type === 'user' ? 'text-blue-100' : 'text-gray-500'}`}>
                        {message.timestamp}
                      </p>
                    </div>
                  </div>
                </div>
              </div>
            ))}
            
            {isAnalyzing && (
              <div className="mb-4 flex justify-start fade-in">
                <div className="flex">
                  <div className="p-2 rounded-full bg-gradient-to-r from-purple-400 to-purple-500 mr-2">
                    <Bot className="w-5 h-5 text-white" />
                  </div>
                  <div className="px-4 py-3 rounded-2xl bg-gradient-to-r from-purple-50 to-purple-100 border border-purple-200">
                    <div className="flex items-center space-x-2">
                      <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-purple-500"></div>
                      <p className="text-sm text-purple-700">Analyzing image with AI models...</p>
                    </div>
                  </div>
                </div>
              </div>
            )}
            
            {isTyping && (
              <div className="mb-4 flex justify-start fade-in">
                <div className="flex">
                  <div className="p-2 rounded-full bg-gray-400 mr-2">
                    <Bot className="w-5 h-5 text-white" />
                  </div>
                  <div className="px-4 py-3 rounded-2xl bg-white shadow-md border border-gray-200">
                    <div className="flex space-x-1">
                      <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                      <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{animationDelay: '0.1s'}}></div>
                      <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{animationDelay: '0.2s'}}></div>
                    </div>
                  </div>
                </div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>

          {/* Input Area */}
          <div className="p-4 bg-gray-50 border-t border-gray-200">
            <div className="flex space-x-3">
              {/* Image Upload Buttons */}
              <input
                type="file"
                ref={fileInputRef}
                onChange={handleImageUpload}
                accept="image/*"
                className="hidden"
              />
              
              <button
                onClick={() => fileInputRef.current?.click()}
                className="p-3 bg-gradient-to-r from-green-400 to-green-500 text-white rounded-xl hover:from-green-500 hover:to-green-600 transition-all duration-200 shadow-md hover:shadow-lg transform hover:scale-105"
                title="Upload Image"
              >
                <Upload className="w-5 h-5" />
              </button>
              
              <button
                className="p-3 bg-gradient-to-r from-purple-400 to-purple-500 text-white rounded-xl hover:from-purple-500 hover:to-purple-600 transition-all duration-200 shadow-md hover:shadow-lg transform hover:scale-105"
                title="Take Photo"
              >
                <Camera className="w-5 h-5" />
              </button>

              {/* Text Input */}
              <div className="flex-1 flex space-x-2">
                <input
                  type="text"
                  value={inputText}
                  onChange={(e) => setInputText(e.target.value)}
                  onKeyPress={handleKeyPress}
                  placeholder="Ask me about the image..."
                  className="flex-1 px-4 py-3 border border-gray-300 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all duration-200"
                />
                <button
                  onClick={handleSendMessage}
                  disabled={!inputText.trim()}
                  className="p-3 bg-gradient-to-r from-blue-500 to-blue-600 text-white rounded-xl hover:from-blue-600 hover:to-blue-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 shadow-md hover:shadow-lg transform hover:scale-105 disabled:transform-none"
                >
                  <Send className="w-5 h-5" />
                </button>
              </div>
            </div>
          </div>
        </div>

        {/* Demo Instructions */}
        <div className="mt-6 bg-gradient-to-r from-blue-50 to-purple-50 rounded-xl p-6 border border-blue-100">
          <h3 className="text-lg font-semibold text-gray-800 mb-3">Demo Instructions</h3>
          <div className="grid md:grid-cols-2 gap-4 text-sm text-gray-700">
            <div>
              <h4 className="font-semibold text-blue-600 mb-2">Try These Commands:</h4>
              <ul className="space-y-1">
                <li>• "What do you see in this image?"</li>
                <li>• "Are there any people in the image?"</li>
                <li>• "What colors can you identify?"</li>
                <li>• "Describe what you see"</li>
                <li>• "How many objects are there?"</li>
              </ul>
            </div>
            <div>
              <h4 className="font-semibold text-purple-600 mb-2">Features Demonstrated:</h4>
              <ul className="space-y-1">
                <li>• Real-time image analysis</li>
                <li>• Object detection & recognition</li>
                <li>• Contextual conversation</li>
                <li>• Natural language responses</li>
                <li>• Interactive UI/UX</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ImageRecognitionChatbot;