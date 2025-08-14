import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [review, setReview] = useState('');
  const [result, setResult] = useState(null);
  const [rephrased, setRephrased] = useState('');

  const analyzeReview = async () => {
    try {
      const response = await axios.post('/analyze', { review });
      setResult(response.data);
    } catch (error) {
      console.error('Error analyzing review:', error);
      alert('Failed to analyze review. Check console for details.');
    }
  };

  const rephraseReview = async () => {
    try {
      const response = await axios.post('/analyze', { review });
      setRephrased(response.data.rephrased);
    } catch (error) {
      console.error('Error rephrasing review:', error);
      alert('Failed to rephrase review. Check console for details.');
    }
  };

  const exportReview = () => {
    if (!result) return;
    const data = `Review: ${review}\nSentiment: ${result.sentiment} (score: ${result.score})\nExplanation: ${result.explanation}\nRephrased: ${rephrased || 'N/A'}`;
    const blob = new Blob([data], { type: 'text/plain' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'review_analysis.txt';
    a.click();
  };

  return (
    <div className="App">
      <h1>Product Review Sentiment + Reasoning</h1>
      <input
        type="text"
        value={review}
        onChange={(e) => setReview(e.target.value)}
        placeholder="Product review"
      />
      <button onClick={analyzeReview}>Analyze</button>
      <button onClick={rephraseReview}>Rephrase</button>
      {result && (
        <div>
          <p>Sentiment: {result.sentiment} (score: {result.score})</p>
          <p>Explanation: {result.explanation}</p>
          <button onClick={exportReview}>Export to Ticketing System</button>
        </div>
      )}
      {rephrased && (
        <div>
          <textarea
            value={rephrased}
            onChange={(e) => setRephrased(e.target.value)}
            placeholder="Rephrased output (editable)"
          />
        </div>
      )}
    </div>
  );
}

export default App;