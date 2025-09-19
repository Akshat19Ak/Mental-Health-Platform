import { useState, useEffect } from 'react';
import ReactDOM from 'react-dom/client';
import MentalHealthChatbot from './components/MentalHealthChatbot';

interface PredictionResult {
  prediction?: string;
  confidence?: number;
  error?: string;
}

const App = () => {
  const [backendStatus, setBackendStatus] = useState('');
  const [prediction, setPrediction] = useState<PredictionResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [responses, setResponses] = useState([1, 1, 1, 1, 1]); // stress, sleep, motivation, anxiety, social
  const [showChatbot, setShowChatbot] = useState(false);

  // Test backend connection on load
  useEffect(() => {
    fetch('http://127.0.0.1:5000/')
      .then(res => res.json())
      .then(data => setBackendStatus(data.message))
      .catch(err => setBackendStatus('Backend connection failed: ' + (err as Error).message));
  }, []);

  // Test prediction endpoint
  const testPrediction = async () => {
    setLoading(true);
    try {
      const response = await fetch('http://127.0.0.1:5000/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ responses }),
      });
      
      if (response.ok) {
        const result = await response.json();
        setPrediction(result);
      } else {
        const error = await response.json();
        setPrediction({ error: error.error });
      }
    } catch (err) {
      setPrediction({ error: (err as Error).message });
    }
    setLoading(false);
  };

  const updateResponse = (index: number, value: string) => {
    const newResponses = [...responses];
    newResponses[index] = parseInt(value);
    setResponses(newResponses);
  };

  return (
    <div style={{ padding: '20px', fontFamily: 'Arial, sans-serif' }}>
      <h1>Mental Health Platform</h1>
      
      <div style={{ margin: '20px 0', padding: '10px', backgroundColor: '#f0f0f0', borderRadius: '5px' }}>
        <h3>Backend Status:</h3>
        <p>{backendStatus || 'Checking...'}</p>
      </div>

      <div style={{ margin: '20px 0' }}>
        <h3>Mental Health Assessment (1-5 scale):</h3>
        
        <div style={{ margin: '10px 0' }}>
          <label>Stress Level (1=Low, 5=High): </label>
          <input 
            type="number" 
            min="1" 
            max="5" 
            value={responses[0]} 
            onChange={(e) => updateResponse(0, e.target.value)}
          />
        </div>
        
        <div style={{ margin: '10px 0' }}>
          <label>Sleep Quality (1=Poor, 5=Excellent): </label>
          <input 
            type="number" 
            min="1" 
            max="5" 
            value={responses[1]} 
            onChange={(e) => updateResponse(1, e.target.value)}
          />
        </div>
        
        <div style={{ margin: '10px 0' }}>
          <label>Motivation Level (1=Low, 5=High): </label>
          <input 
            type="number" 
            min="1" 
            max="5" 
            value={responses[2]} 
            onChange={(e) => updateResponse(2, e.target.value)}
          />
        </div>
        
        <div style={{ margin: '10px 0' }}>
          <label>Anxiety Level (1=Low, 5=High): </label>
          <input 
            type="number" 
            min="1" 
            max="5" 
            value={responses[3]} 
            onChange={(e) => updateResponse(3, e.target.value)}
          />
        </div>
        
        <div style={{ margin: '10px 0' }}>
          <label>Social Connection (1=Low, 5=High): </label>
          <input 
            type="number" 
            min="1" 
            max="5" 
            value={responses[4]} 
            onChange={(e) => updateResponse(4, e.target.value)}
          />
        </div>

        <button 
          onClick={testPrediction} 
          disabled={loading}
          style={{ 
            padding: '10px 20px', 
            backgroundColor: '#007cba', 
            color: 'white', 
            border: 'none', 
            borderRadius: '5px',
            cursor: loading ? 'not-allowed' : 'pointer'
          }}
        >
          {loading ? 'Analyzing...' : 'Get Mental Health Assessment'}
        </button>
      </div>

      {prediction && (
        <div style={{ 
          margin: '20px 0', 
          padding: '15px', 
          backgroundColor: prediction.error ? '#ffebee' : '#e8f5e8', 
          borderRadius: '5px',
          border: prediction.error ? '1px solid #f44336' : '1px solid #4caf50'
        }}>
          <h3>Assessment Result:</h3>
          {prediction.error ? (
            <p style={{ color: '#f44336' }}>Error: {prediction.error}</p>
          ) : (
            <div>
              <p><strong>Risk Level:</strong> {prediction.prediction}</p>
              <p><strong>Confidence:</strong> {prediction.confidence}%</p>
            </div>
          )}
        </div>
      )}

      {/* Chatbot Section */}
      <div style={{ margin: '40px 0', borderTop: '2px solid #e0e0e0', paddingTop: '30px' }}>
        <h2 style={{ textAlign: 'center', color: '#333', marginBottom: '20px' }}>
          💬 AI Mental Health Support Chatbot
        </h2>
        <p style={{ textAlign: 'center', color: '#666', marginBottom: '20px' }}>
          Chat with our AI-powered mental health support bot for personalized guidance and emotional support.
        </p>
        
        <div style={{ display: 'flex', justifyContent: 'center', marginBottom: '20px' }}>
          <button 
            onClick={() => setShowChatbot(!showChatbot)}
            style={{ 
              padding: '12px 24px', 
              backgroundColor: showChatbot ? '#dc2626' : '#059669', 
              color: 'white', 
              border: 'none', 
              borderRadius: '8px',
              cursor: 'pointer',
              fontSize: '16px',
              fontWeight: 'bold'
            }}
          >
            {showChatbot ? '❌ Close Chat' : '💚 Start Chatting'}
          </button>
        </div>

        {showChatbot && (
          <div style={{ 
            maxWidth: '800px', 
            margin: '0 auto', 
            border: '2px solid #e0e0e0', 
            borderRadius: '12px',
            overflow: 'hidden',
            boxShadow: '0 4px 12px rgba(0,0,0,0.1)'
          }}>
            <MentalHealthChatbot 
              apiUrl="http://127.0.0.1:5000"
              userId={`user_${Date.now()}`}
              position="embedded"
            />
          </div>
        )}
      </div>

      {/* Features Overview */}
      <div style={{ margin: '40px 0', padding: '30px', backgroundColor: '#f8f9fa', borderRadius: '12px' }}>
        <h2 style={{ textAlign: 'center', color: '#333', marginBottom: '30px' }}>
          🧠 Platform Features
        </h2>
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '20px' }}>
          <div style={{ padding: '20px', backgroundColor: 'white', borderRadius: '8px', boxShadow: '0 2px 4px rgba(0,0,0,0.1)' }}>
            <h3 style={{ color: '#007cba', marginBottom: '10px' }}>📊 Mental Health Assessment</h3>
            <p style={{ color: '#666' }}>Quick psychological screening using validated tools like PHQ-9 and GAD-7 scales.</p>
          </div>
          <div style={{ padding: '20px', backgroundColor: 'white', borderRadius: '8px', boxShadow: '0 2px 4px rgba(0,0,0,0.1)' }}>
            <h3 style={{ color: '#007cba', marginBottom: '10px' }}>🤖 AI-Powered Chatbot</h3>
            <p style={{ color: '#666' }}>24/7 conversational support with real-time sentiment analysis and crisis detection.</p>
          </div>
          <div style={{ padding: '20px', backgroundColor: 'white', borderRadius: '8px', boxShadow: '0 2px 4px rgba(0,0,0,0.1)' }}>
            <h3 style={{ color: '#007cba', marginBottom: '10px' }}>📈 Sentiment Tracking</h3>
            <p style={{ color: '#666' }}>Advanced emotion recognition and mood tracking with personalized insights.</p>
          </div>
        </div>
      </div>
    </div>
  );
};

ReactDOM.createRoot(document.getElementById('root')!).render(<App />);
