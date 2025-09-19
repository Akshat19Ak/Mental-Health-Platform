"""
Mental Health Sentiment Analysis Chatbot
Advanced AI-powered chatbot for mental health support and sentiment analysis
"""

import os
import json
import datetime
from textblob import TextBlob
from groq import Groq
from typing import Dict, List, Tuple
import re

class MentalHealthChatbot:
    def __init__(self, groq_api_key: str = None):
        """Initialize the Mental Health Chatbot"""
        self.groq_api_key = groq_api_key or os.getenv('GROQ_API_KEY')
        
        if not self.groq_api_key:
            raise ValueError("GROQ API Key is required. Set GROQ_API_KEY environment variable or pass it directly.")
        
        self.client = Groq(api_key=self.groq_api_key)
        self.chat_history_dir = "chat_histories"
        self.ensure_directories()
        
        # Mental health keywords for enhanced analysis
        self.mental_health_keywords = {
            'anxiety': ['anxious', 'worried', 'nervous', 'panic', 'fear', 'scared'],
            'depression': ['sad', 'depressed', 'hopeless', 'empty', 'worthless', 'down'],
            'stress': ['stressed', 'overwhelmed', 'pressure', 'burden', 'exhausted'],
            'positive': ['happy', 'excited', 'good', 'great', 'wonderful', 'amazing', 'better'],
            'support': ['help', 'support', 'guidance', 'advice', 'listen', 'care']
        }
        
        # System prompt for mental health support
        self.system_prompt = """You are a compassionate and professional mental health support chatbot designed specifically for college students. Your role is to:

1. Provide empathetic, non-judgmental support
2. Offer evidence-based coping strategies and techniques
3. Help students identify their emotions and thoughts
4. Suggest practical mental wellness activities
5. Know when to recommend professional help
6. Be culturally sensitive and inclusive
7. Maintain appropriate boundaries as a supportive tool, not a replacement for professional therapy

Guidelines:
- Always respond with empathy and understanding
- Ask thoughtful follow-up questions to better understand the student's situation
- Provide specific, actionable advice when appropriate
- Encourage self-care and healthy habits
- If someone expresses suicidal thoughts or severe distress, immediately suggest contacting emergency services or campus counseling
- Keep responses conversational but professional
- Validate their feelings while offering hope and practical solutions
- Remember this is for higher education students, so consider academic stress, social pressures, and life transitions

Always end with a supportive question or encouragement to continue the conversation."""

    def ensure_directories(self):
        """Create necessary directories"""
        if not os.path.exists(self.chat_history_dir):
            os.makedirs(self.chat_history_dir)

    def analyze_sentiment(self, text: str) -> Dict:
        """Analyze sentiment of user input using multiple approaches"""
        # TextBlob sentiment analysis
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity  # -1 to 1
        subjectivity = blob.sentiment.subjectivity  # 0 to 1
        
        # Mental health keyword analysis
        text_lower = text.lower()
        keyword_scores = {}
        
        for category, keywords in self.mental_health_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            if score > 0:
                keyword_scores[category] = score
        
        # Determine overall sentiment
        if polarity >= 0.3:
            sentiment = "Positive"
        elif polarity <= -0.3:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"
        
        # Determine mental health indicators
        mental_health_flags = []
        if keyword_scores.get('anxiety', 0) > 0:
            mental_health_flags.append("anxiety_indicators")
        if keyword_scores.get('depression', 0) > 0:
            mental_health_flags.append("depression_indicators")
        if keyword_scores.get('stress', 0) > 0:
            mental_health_flags.append("stress_indicators")
        
        # Risk assessment
        risk_level = "low"
        crisis_keywords = ['suicide', 'kill myself', 'end it all', 'can\'t go on', 'want to die']
        if any(keyword in text_lower for keyword in crisis_keywords):
            risk_level = "high"
        elif polarity < -0.5 or keyword_scores.get('depression', 0) > 2:
            risk_level = "medium"
        
        return {
            "sentiment": sentiment,
            "polarity": round(polarity, 3),
            "subjectivity": round(subjectivity, 3),
            "mental_health_keywords": keyword_scores,
            "mental_health_flags": mental_health_flags,
            "risk_level": risk_level,
            "timestamp": datetime.datetime.now().isoformat()
        }

    def generate_response(self, user_message: str, chat_history: List[Dict] = None) -> str:
        """Generate AI response using Groq"""
        try:
            # Prepare conversation history for context
            messages = [{"role": "system", "content": self.system_prompt}]
            
            if chat_history:
                for chat in chat_history[-5:]:  # Last 5 messages for context
                    messages.append({"role": "user", "content": chat.get("user_message", "")})
                    messages.append({"role": "assistant", "content": chat.get("bot_response", "")})
            
            messages.append({"role": "user", "content": user_message})
            
            # Call Groq API
            chat_completion = self.client.chat.completions.create(
                messages=messages,
                model="llama-3.1-8b-instant",  # Updated to current model
                temperature=0.7,
                max_tokens=500,
                top_p=1,
                stream=False
            )
            
            return chat_completion.choices[0].message.content
            
        except Exception as e:
            return f"I'm here to help, but I'm experiencing some technical difficulties right now. Could you please try again? In the meantime, if you're feeling distressed, please consider reaching out to your campus counseling center or a trusted friend. Error: {str(e)}"

    def save_chat_session(self, user_id: str, chat_data: Dict):
        """Save chat session with sentiment analysis"""
        filename = f"{self.chat_history_dir}/user_{user_id}_{datetime.date.today()}.json"
        
        # Load existing data or create new
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
        else:
            data = {
                "user_id": user_id,
                "date": str(datetime.date.today()),
                "sessions": [],
                "daily_sentiment_summary": {}
            }
        
        data["sessions"].append(chat_data)
        
        # Update daily sentiment summary
        sentiment = chat_data["sentiment_analysis"]["sentiment"]
        risk_level = chat_data["sentiment_analysis"]["risk_level"]
        
        if "sentiment_counts" not in data["daily_sentiment_summary"]:
            data["daily_sentiment_summary"]["sentiment_counts"] = {"Positive": 0, "Negative": 0, "Neutral": 0}
            data["daily_sentiment_summary"]["risk_levels"] = {"low": 0, "medium": 0, "high": 0}
        
        data["daily_sentiment_summary"]["sentiment_counts"][sentiment] += 1
        data["daily_sentiment_summary"]["risk_levels"][risk_level] += 1
        data["daily_sentiment_summary"]["last_updated"] = datetime.datetime.now().isoformat()
        
        # Save to file
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        return filename

    def get_chat_history(self, user_id: str) -> List[Dict]:
        """Get recent chat history for user"""
        filename = f"{self.chat_history_dir}/user_{user_id}_{datetime.date.today()}.json"
        
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get("sessions", [])
        return []

    def process_message(self, user_message: str, user_id: str = "anonymous") -> Dict:
        """Main method to process user message and return response with sentiment analysis"""
        
        # Clean and validate input
        user_message = user_message.strip()
        if not user_message:
            return {
                "error": "Please enter a message to continue our conversation."
            }
        
        # Get chat history for context
        chat_history = self.get_chat_history(user_id)
        
        # Analyze sentiment
        sentiment_analysis = self.analyze_sentiment(user_message)
        
        # Generate AI response
        bot_response = self.generate_response(user_message, chat_history)
        
        # Prepare chat data
        chat_data = {
            "timestamp": datetime.datetime.now().isoformat(),
            "user_message": user_message,
            "bot_response": bot_response,
            "sentiment_analysis": sentiment_analysis,
            "session_id": len(chat_history) + 1
        }
        
        # Save chat session
        saved_file = self.save_chat_session(user_id, chat_data)
        
        # Prepare response
        response = {
            "bot_response": bot_response,
            "sentiment_analysis": sentiment_analysis,
            "saved_to": saved_file,
            "session_info": {
                "user_id": user_id,
                "session_count": len(chat_history) + 1,
                "timestamp": chat_data["timestamp"]
            }
        }
        
        # Add crisis intervention if needed
        if sentiment_analysis["risk_level"] == "high":
            response["crisis_alert"] = {
                "message": "⚠️ Crisis Support Needed: Please contact emergency services (911) or campus counseling center immediately.",
                "resources": [
                    "National Suicide Prevention Lifeline: 988",
                    "Crisis Text Line: Text HOME to 741741",
                    "Campus Counseling Center: Contact your institution"
                ]
            }
        
        return response

# Example usage and testing
if __name__ == "__main__":
    # Test the chatbot (you'll need to set your GROQ API key)
    try:
        chatbot = MentalHealthChatbot()
        
        # Test messages
        test_messages = [
            "I'm feeling really anxious about my upcoming exams",
            "I've been feeling really down lately and can't seem to motivate myself",
            "I'm having trouble sleeping and feel overwhelmed with everything"
        ]
        
        for message in test_messages:
            print(f"\nUser: {message}")
            response = chatbot.process_message(message, "test_user")
            print(f"Bot: {response['bot_response']}")
            print(f"Sentiment: {response['sentiment_analysis']['sentiment']} (Risk: {response['sentiment_analysis']['risk_level']})")
            
    except Exception as e:
        print(f"Error: {e}")
        print("Please set your GROQ API key in environment variables or pass it directly to the chatbot.")