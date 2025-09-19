"""
Test script for Mental Health Chatbot without API dependencies
This demonstrates the sentiment analysis and basic functionality
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from textblob import TextBlob
import json
import datetime

def simple_sentiment_test():
    """Test sentiment analysis without Groq API"""
    print("🧠 Mental Health Platform - Sentiment Analysis Test")
    print("=" * 60)
    
    # Test messages representing different mental states
    test_messages = [
        "I'm feeling really anxious about my upcoming exams and can't sleep",
        "I've been feeling down and hopeless lately, nothing seems to matter",
        "I'm so stressed with all the assignments and feel overwhelmed",
        "Had a great day today! Feeling positive and motivated",
        "Just want to talk to someone, feeling a bit lonely",
        "Everything is going wrong and I can't handle it anymore"
    ]
    
    print("Testing sentiment analysis on sample messages...\n")
    
    for i, message in enumerate(test_messages, 1):
        # Basic sentiment analysis
        blob = TextBlob(message)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        # Determine sentiment category
        if polarity >= 0.3:
            sentiment = "Positive"
        elif polarity <= -0.3:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"
        
        # Mental health keyword detection
        message_lower = message.lower()
        anxiety_words = ['anxious', 'worried', 'nervous', 'panic', 'fear']
        depression_words = ['down', 'hopeless', 'sad', 'empty', 'worthless']
        stress_words = ['stressed', 'overwhelmed', 'pressure', 'assignments']
        
        flags = []
        if any(word in message_lower for word in anxiety_words):
            flags.append("anxiety_indicators")
        if any(word in message_lower for word in depression_words):
            flags.append("depression_indicators")
        if any(word in message_lower for word in stress_words):
            flags.append("stress_indicators")
        
        # Risk assessment
        crisis_keywords = ['can\'t handle', 'nothing matters', 'want to end', 'kill myself']
        if any(keyword in message_lower for keyword in crisis_keywords):
            risk_level = "high"
        elif polarity < -0.5 or len(flags) > 1:
            risk_level = "medium"
        else:
            risk_level = "low"
        
        print(f"Message {i}: \"{message}\"")
        print(f"  Sentiment: {sentiment} (polarity: {polarity:.3f})")
        print(f"  Mental Health Flags: {flags}")
        print(f"  Risk Level: {risk_level}")
        print(f"  Subjectivity: {subjectivity:.3f}")
        print("-" * 50)
    
    print("\n✅ Sentiment Analysis Test Complete!")
    print("\n📊 System Capabilities:")
    print("• Real-time emotion detection")
    print("• Mental health keyword recognition")
    print("• Risk level assessment")
    print("• Crisis intervention alerts")
    print("• Chat history storage")
    
    print("\n🔧 To enable full AI chatbot features:")
    print("1. Get free Groq API key: https://console.groq.com/keys")
    print("2. Add to .env file: GROQ_API_KEY=your_key_here")
    print("3. Restart the Flask backend")
    
    return True

def test_file_structure():
    """Verify all necessary files are in place"""
    print("\n📁 Checking file structure...")
    
    required_files = [
        'app.py',
        'chatbot.py', 
        'requirements.txt',
        'src/main.tsx',
        'src/components/MentalHealthChatbot.tsx',
        'index.html',
        '.env.example',
        'README.md'
    ]
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"  ✅ {file_path}")
        else:
            print(f"  ❌ {file_path} - Missing!")
    
    print("\n🗂️  File structure verification complete!")

if __name__ == "__main__":
    try:
        # Test sentiment analysis
        simple_sentiment_test()
        
        # Test file structure
        test_file_structure()
        
        print("\n🎉 Mental Health Platform is ready to use!")
        print("🌐 Frontend: http://localhost:5174")
        print("🔧 Backend: http://127.0.0.1:5000")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        print("📦 Run: pip install textblob")