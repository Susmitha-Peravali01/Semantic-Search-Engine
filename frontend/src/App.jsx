
import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleSearch = async (e) => {
    e.preventDefault();
    if (!query) return;

    setLoading(true);
    try {
      const response = await axios.get(`http://localhost:5000/search?query=${query}`);
      setResults(response.data);
    } catch (error) {
      console.error("Error fetching search results:", error);
      alert("Error searching. Is the backend running? " + error.message);
    }
    setLoading(false);
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>Semantic Search Engine</h1>
        <form onSubmit={handleSearch}>
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search by meaning (e.g., 'healthy food')..."
          />
          <button type="submit" disabled={loading}>
            {loading ? 'Searching...' : 'Search'}
          </button>
        </form>
      </header>
      <main className="results-container">
        {results.length > 0 ? (
          results.map((result, index) => (
            <div key={index} className="result-item">
              <h2>{result.title}</h2>
              <p>{result.content}</p>
              {result.score && <span className="score">Match Score: {result.score.toFixed(4)}</span>}
            </div>
          ))
        ) : (
          !loading && <p className="no-results">No relevant documents found. Try a different query!</p>
        )}
      </main>
    </div>
  );
}

export default App;
