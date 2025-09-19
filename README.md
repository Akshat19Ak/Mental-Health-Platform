# 🧠 Mental Health Platform - Complete Setup Guide

## 🎯 Project Overview

This is an **Advanced Mental Health Support System** designed for college students with:

- **AI-Powered Chatbot** with Groq API integration
- **Real-time Sentiment Analysis** and mood tracking
- **Mental Health Risk Assessment** using ML models
- **Chat History & Analytics** for monitoring trends
- **Crisis Detection** with immediate intervention alerts

## 📊 Key Features

### 1. Mental Health Assessment Tool
- 5-factor psychological screening (Stress, Sleep, Motivation, Anxiety, Social)
- Machine Learning risk prediction with confidence scores
- Real-time results with color-coded feedback

### 2. AI Chatbot Support
- **Advanced Natural Language Processing** using Groq's Llama 3.1 models
- **Sentiment Analysis** with TextBlob + custom mental health keywords
- **Crisis Detection** with automatic intervention protocols
- **Chat History Persistence** with daily analytics
- **Confidential & Secure** conversation storage

### 3. Analytics Dashboard
- User engagement metrics
- Sentiment distribution analysis
- Risk level tracking
- Mental health trend identification

## 🚀 Quick Start Guide

### Step 1: Get Your Free Groq API Key
1. Visit [https://console.groq.com/keys](https://console.groq.com/keys)
2. Sign up for a free account (no credit card required)
3. Generate a new API key
4. Copy the API key

### Step 2: Configure Environment
1. Open the `.env` file in the project root
2. Add your API key:
```
GROQ_API_KEY=your_api_key_here
```

### Step 3: Start the Application
Backend should already be running on `http://127.0.0.1:5000`
Frontend should be running on `http://localhost:5174`

## 🔧 Technical Architecture

### Backend (Flask + Python)
- **Flask** web framework with CORS enabled
- **Groq API** for advanced language understanding
- **TextBlob** for sentiment analysis
- **Scikit-learn** for risk assessment ML model
- **JSON storage** for chat histories and analytics

### Frontend (React + TypeScript)
- **React 18** with TypeScript for type safety
- **Vite** for fast development and hot reloading
- **Responsive design** that works on all devices
- **Real-time chat interface** with sentiment visualization

### AI & ML Components
1. **Groq Llama 3.1 Model**: Advanced conversational AI
2. **Custom Sentiment Engine**: Mental health-specific keyword analysis
3. **Risk Assessment Model**: Logistic regression for mental health screening
4. **Crisis Detection**: Pattern recognition for emergency situations

## 📱 Integration Options

### Website Widget
The chatbot can be integrated into any website as a floating widget:

```typescript
import MentalHealthChatbot from './components/MentalHealthChatbot';

// Floating widget (bottom-right corner)
<MentalHealthChatbot 
  apiUrl="http://your-server.com" 
  position="bottom-right" 
  userId="user123"
/>

// Embedded in page
<MentalHealthChatbot 
  apiUrl="http://your-server.com" 
  position="embedded" 
  userId="user123"
/>
```

## 🎯 API Endpoints

### Core Mental Health Assessment
- `GET /` - Health check
- `POST /predict` - Mental health risk assessment

### Chatbot Features
- `POST /chatbot` - Process chat messages
- `GET /chatbot/history/<user_id>` - Get chat history
- `GET /chatbot/analytics` - Platform analytics

### Example API Usage

```javascript
// Mental Health Assessment
const assessmentData = {
  responses: [3, 2, 4, 3, 2] // [stress, sleep, motivation, anxiety, social]
};

// Chat with AI
const chatData = {
  message: "I'm feeling anxious about my exams",
  user_id: "student123"
};
```

## 🔒 Privacy & Security

- **Anonymous by default** - Users identified only by random IDs
- **Local data storage** - All chat histories stored on your server
- **No personal information required** - Complete privacy protection
- **Crisis intervention protocols** - Automatic detection and response

## 🏥 Mental Health Integration

### Validated Assessment Tools
- Based on **PHQ-9** (depression screening)
- **GAD-7** (anxiety assessment) principles
- **Stress and social support** evaluation
- **Sleep quality** assessment

### Professional Standards
- **Evidence-based responses** from trained AI models
- **Appropriate referrals** to professional help when needed
- **Crisis intervention** with emergency contact information
- **Cultural sensitivity** and inclusive language

## 📊 Sentiment Analysis Details

### Real-time Analysis
- **Polarity Score**: -1 (very negative) to +1 (very positive)
- **Subjectivity**: 0 (objective) to 1 (subjective)
- **Mental Health Keywords**: Anxiety, depression, stress indicators
- **Risk Assessment**: Low, medium, high risk categorization

### Crisis Detection Keywords
- Automatically detects: suicide ideation, self-harm, severe distress
- Immediate intervention: Emergency contacts and resources
- Professional referral: Campus counseling and helplines

## 🎨 Customization Options

### Appearance
- Customize colors, fonts, and layout
- Brand integration with your institution
- Multiple language support capability

### Functionality
- Add custom mental health questionnaires
- Integrate with campus counseling systems
- Custom crisis intervention protocols

## 📈 Analytics & Reporting

### User Insights
- Daily/weekly/monthly usage patterns
- Sentiment trends over time
- Most common mental health concerns
- Crisis intervention statistics

### Institutional Benefits
- Anonymous population mental health data
- Early warning system for campus-wide issues
- Resource allocation insights
- Policy development support

## 🛠️ Troubleshooting

### Common Issues

1. **Chatbot not responding**
   - Check GROQ_API_KEY in .env file
   - Verify API key is valid
   - Check internet connection

2. **Frontend not loading**
   - Ensure both servers are running
   - Check for port conflicts
   - Verify React dependencies installed

3. **Sentiment analysis not working**
   - TextBlob should auto-download language models
   - Check Python package installations

## 🚀 Deployment Ready

This platform is designed to be:
- **Beginner-friendly** with clear documentation
- **Production-ready** with proper error handling
- **Scalable** for large student populations
- **Maintainable** with clean code architecture

## 📞 Support Resources

### Included in Platform
- National Suicide Prevention Lifeline: 988
- Crisis Text Line: Text HOME to 741741
- Campus counseling center integration

### Development Support
- Comprehensive error logging
- Debug modes for development
- API documentation and examples

---

**Ready to help students with AI-powered mental health support! 🧠💚**