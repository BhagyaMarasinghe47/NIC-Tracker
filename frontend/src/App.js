import React, { useState } from 'react';
import './App.css';

function App() {
  // State for NIC input
  const [nicInput, setNicInput] = useState('');
  
  // State for validation result
  const [result, setResult] = useState(null);
  
  // State for loading
  const [loading, setLoading] = useState(false);
  
  // State for error
  const [error, setError] = useState(null);

  // Handle input change
  const handleInputChange = (e) => {
    setNicInput(e.target.value);
    // Clear previous results when user types
    setResult(null);
    setError(null);
  };

  // Handle form submission
  const handleValidate = async (e) => {
    e.preventDefault();
    
    // Reset states
    setResult(null);
    setError(null);
    setLoading(true);

    try {
      // Call backend API
      const response = await fetch('http://localhost:5000/validate-nic', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ nic: nicInput }),
      });

      const data = await response.json();
      
      if (response.ok) {
        setResult(data);
      } else {
        setError(data.error || 'Failed to validate NIC');
      }
    } catch (err) {
      setError('Failed to connect to the backend. Make sure the API server is running on http://localhost:5000');
    } finally {
      setLoading(false);
    }
  };

  // Handle clear
  const handleClear = () => {
    setNicInput('');
    setResult(null);
    setError(null);
  };

  return (
    <div className="App">
      <div className="container">
        <header className="header">
          <h1>🇱🇰 Sri Lankan NIC Validator</h1>
          <p className="subtitle">Using Deterministic Finite Automaton (DFA)</p>
        </header>

        <div className="info-box">
          <h3>Accepted Formats:</h3>
          <ul>
            <li><strong>Old Format:</strong> 9 digits followed by V or X (e.g., 981234567V)</li>
            <li><strong>New Format:</strong> 12 digits (e.g., 199812345678)</li>
          </ul>
        </div>

        <form onSubmit={handleValidate} className="validation-form">
          <div className="input-group">
            <label htmlFor="nic-input">Enter NIC Number:</label>
            <input
              id="nic-input"
              type="text"
              value={nicInput}
              onChange={handleInputChange}
              placeholder="e.g., 981234567V or 199812345678"
              className="nic-input"
              disabled={loading}
            />
          </div>

          <div className="button-group">
            <button 
              type="submit" 
              className="btn btn-validate"
              disabled={loading || !nicInput.trim()}
            >
              {loading ? 'Validating...' : 'Validate NIC'}
            </button>
            
            <button 
              type="button" 
              className="btn btn-clear"
              onClick={handleClear}
              disabled={loading}
            >
              Clear
            </button>
          </div>
        </form>

        {/* Error Display */}
        {error && (
          <div className="result-box error-box">
            <h3>❌ Error</h3>
            <p>{error}</p>
          </div>
        )}

        {/* Result Display */}
        {result && (
          <div className={`result-box ${result.result === 'ACCEPT' ? 'accept-box' : 'reject-box'}`}>
            <h3>
              {result.result === 'ACCEPT' ? '✅ ACCEPT' : '❌ REJECT'}
            </h3>
            
            <div className="result-details">
              <p><strong>Input:</strong> {result.input}</p>
              
              {result.result === 'ACCEPT' ? (
                <>
                  <p><strong>Format:</strong> {result.details.format}</p>
                  <p><strong>Final State:</strong> {result.details.final_state}</p>
                  <p className="success-message">
                    ✓ This NIC number has a valid structural format.
                  </p>
                </>
              ) : (
                <>
                  <p><strong>Reason:</strong> {result.details.reason}</p>
                  <p><strong>Final State:</strong> {result.details.final_state}</p>
                  <p className="error-message">
                    ✗ This NIC number does not match the accepted formats.
                  </p>
                </>
              )}
            </div>

            {/* State Trace for Educational Purposes */}
            {result.details.state_trace && (
              <div className="state-trace">
                <h4>DFA State Transitions:</h4>
                <p className="trace-path">
                  {result.details.state_trace.join(' → ')}
                </p>
              </div>
            )}
          </div>
        )}

        <footer className="footer">
          <p><strong>Note:</strong> This validator only checks the structural format.</p>
          <p>It does not validate age, year, or check against a database.</p>
        </footer>
      </div>
    </div>
  );
}

export default App;
