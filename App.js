import logo from './logo.svg';
import './App.css';
import React, { useState } from 'react';
function App() {

 const [age, setAge] = useState('');
 
 const [name, setSetname] = useState('');
  const [responseMessage, setResponseMessage] = useState('');
   const [responsTest, setresponsTest] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!age) return;

    try {
      const response = await fetch('http://127.0.0.1:8000/api/predict-salary', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ 
          age: parseInt(age)
        
        }), // Send age as an integer
      });

      const data = await response.json();
      if (response.ok) {
        setResponseMessage(data.message);


      } else {
        setResponseMessage('Something went wrong.');
      }
    } catch (error) {
      console.error('Error connecting to backend:', error);
      setResponseMessage('Failed to connect to Python backend.');
    }
  };

  return (
    <div style={{ padding: '20px' }}>
      <h2>Age Entry</h2>
      <form onSubmit={handleSubmit}>
        <input
          type="number"
          value={age}
          onChange={(e) => setAge(e.target.value)}
          placeholder="Enter Age"
          style={{ padding: '8px', marginRight: '10px', width: '150px' }}
        />
        <input
          type="string"
          value={name}
          onChange={(e) => setSetname(e.target.value)}
          placeholder="Enter name"
          style={{ padding: '8px', marginRight: '10px', width: '150px' }}
        />
        <button type="submit" style={{ padding: '8px 16px' }}>
          Submit to Backend
        </button>

      </form>

      {responseMessage && (
        <p style={{ marginTop: '15px', fontWeight: 'bold' }}>
          {responseMessage}
        </p>
      )}

       {responsTest && (
        <p style={{ marginTop: '15px', fontWeight: 'bold' }}>
          {responsTest}
        </p>
      )}
    </div>
  );
}

export default App;
