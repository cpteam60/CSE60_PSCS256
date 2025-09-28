import os
from typing import List, Dict, Optional
import json

class NLPService:
    def __init__(self) -> None:
        self.provider = os.getenv("LLM_PROVIDER", "stub")
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.anthropic_api_key = os.getenv("ANTHROPIC_API_KEY")

    def complete(self, messages: List[Dict[str, str]], image_analysis: Optional[Dict] = None) -> str:
        """Generate AI response based on messages and optional image analysis"""
        try:
            if self.provider == "openai" and self.openai_api_key:
                return self._call_openai(messages, image_analysis)
            elif self.provider == "anthropic" and self.anthropic_api_key:
                return self._call_anthropic(messages, image_analysis)
            else:
                return self._generate_stub_response(messages, image_analysis)
        except Exception as e:
            print(f"NLP service error: {e}")
            return f"I apologize, but I'm having trouble processing your request right now. Error: {str(e)}"

    def _call_openai(self, messages: List[Dict[str, str]], image_analysis: Optional[Dict] = None) -> str:
        """Call OpenAI API for text completion"""
        try:
            from openai import OpenAI
            client = OpenAI(api_key=self.openai_api_key)
            
            # Prepare system message with image analysis context
            system_message = {
                "role": "system",
                "content": "You are an AI assistant that helps users understand images and answer questions about them. Be helpful, accurate, and engaging."
            }
            
            if image_analysis:
                analysis_text = f"Image Analysis: {image_analysis.get('caption', 'No description available')}"
                if image_analysis.get('objects'):
                    objects_text = ", ".join([f"{obj['class']} ({obj['confidence']:.2f})" for obj in image_analysis['objects']])
                    analysis_text += f"\nDetected Objects: {objects_text}"
                
                system_message["content"] += f"\n\nCurrent image analysis: {analysis_text}"
            
            # Prepare messages for API
            api_messages = [system_message] + messages
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=api_messages,
                max_tokens=500,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return f"OpenAI service temporarily unavailable: {str(e)}"

    def _call_anthropic(self, messages: List[Dict[str, str]], image_analysis: Optional[Dict] = None) -> str:
        """Call Anthropic API for text completion"""
        try:
            import anthropic
            
            client = anthropic.Anthropic(api_key=self.anthropic_api_key)
            
            # Prepare context with image analysis
            context = ""
            if image_analysis:
                context = f"Image Analysis: {image_analysis.get('caption', 'No description available')}"
                if image_analysis.get('objects'):
                    objects_text = ", ".join([f"{obj['class']} ({obj['confidence']:.2f})" for obj in image_analysis['objects']])
                    context += f"\nDetected Objects: {objects_text}"
            
            # Convert messages to Anthropic format
            prompt = context + "\n\n" if context else ""
            for msg in messages:
                if msg["role"] == "user":
                    prompt += f"Human: {msg['content']}\n"
                elif msg["role"] == "assistant":
                    prompt += f"Assistant: {msg['content']}\n"
            
            prompt += "Assistant:"
            
            response = client.completions.create(
                model="claude-3-sonnet-20240229",
                prompt=prompt,
                max_tokens_to_sample=500,
                temperature=0.7
            )
            
            return response.completion.strip()
            
        except Exception as e:
            print(f"Anthropic API error: {e}")
            return f"Anthropic service temporarily unavailable: {str(e)}"

    def _generate_stub_response(self, messages: List[Dict[str, str]], image_analysis: Optional[Dict] = None) -> str:
        """Generate a helpful stub response when no AI service is available"""
        last_message = messages[-1]["content"] if messages else ""
        
        if image_analysis:
            objects = image_analysis.get('objects', [])
            caption = image_analysis.get('caption', '')
            
            if objects:
                # Create detailed object analysis
                object_details = []
                for obj in objects:
                    class_name = obj.get('class', 'object')
                    confidence = obj.get('confidence', 0)
                    object_details.append(f"{class_name} ({confidence:.0%} confidence)")
                
                # Generate contextual response based on detected objects
                response = self._generate_contextual_response(objects, last_message, caption)
                return response
            else:
                return f"I've analyzed the image: {caption}\n\nRegarding your question: {last_message}"
        else:
            return f"Hello! I'm your AI Image Recognition Assistant. Upload an image or take a photo, and I'll analyze it and answer your questions about what I see."

    def _generate_contextual_response(self, objects: List[Dict], question: str, caption: str) -> str:
        """Generate contextual responses based on detected objects"""
        import random
        
        # Object-specific responses
        object_responses = {
            "person": [
                "I can see a person in the image. They appear to be in a natural pose.",
                "There's a person visible in the scene. The lighting and positioning look good.",
                "I detected a person in this image. They seem to be the main subject."
            ],
            "car": [
                "I can see a car in the image. It appears to be a vehicle in the scene.",
                "There's a car visible. It looks like it might be parked or in motion.",
                "I detected a car in this image. The vehicle is clearly visible."
            ],
            "dog": [
                "I can see a dog in the image! It looks like a friendly companion.",
                "There's a dog visible in the scene. It appears to be well-behaved.",
                "I detected a dog in this image. What a cute pet!"
            ],
            "cat": [
                "I can see a cat in the image! It looks like a graceful feline.",
                "There's a cat visible in the scene. It appears to be relaxed.",
                "I detected a cat in this image. Such a beautiful animal!"
            ],
            "bicycle": [
                "I can see a bicycle in the image. It looks like a mode of transportation.",
                "There's a bicycle visible in the scene. It appears to be well-maintained.",
                "I detected a bicycle in this image. Great for eco-friendly travel!"
            ],
            "laptop": [
                "I can see a laptop in the image. It looks like a modern computer.",
                "There's a laptop visible in the scene. It appears to be in good condition.",
                "I detected a laptop in this image. Perfect for work or study!"
            ]
        }
        
        # Get primary object for detailed response
        primary_object = objects[0] if objects else None
        object_class = primary_object.get('class', 'object') if primary_object else 'object'
        
        # Generate base response
        if object_class in object_responses:
            base_response = random.choice(object_responses[object_class])
        else:
            base_response = f"I can see a {object_class} in this image."
        
        # Add confidence and scene context
        confidence = primary_object.get('confidence', 0) if primary_object else 0
        response = f"{base_response} I'm {confidence:.0%} confident about this detection."
        
        # Add scene description
        if caption:
            response += f" {caption}"
        
        # Add educational context
        educational_context = {
            "person": " People are the most common subjects in photos and can be detected with high accuracy.",
            "car": " Vehicles are important objects in urban scenes and transportation contexts.",
            "dog": " Dogs are popular pets and are often featured in family photos.",
            "cat": " Cats are beloved pets known for their independence and grace.",
            "bicycle": " Bicycles are eco-friendly transportation and great for exercise.",
            "laptop": " Laptops are essential tools for work, study, and entertainment."
        }
        
        if object_class in educational_context:
            response += educational_context[object_class]
        
        # Address the user's question
        if question and question.strip():
            response += f"\n\nRegarding your question '{question}': I can provide more details about what I see in this image. Feel free to ask me specific questions about the objects, scene, or any other aspects you're curious about!"
        
        return response
