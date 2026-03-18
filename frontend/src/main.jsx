
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './index.css'

console.log("React is mounting to root...");

const rootElement = document.getElementById('root');
if (!rootElement) {
  console.error("Failed to find the root element");
  document.body.innerHTML = '<h1 style="color: red">Error: Root element not found!</h1>';
} else {
  try {
    const root = ReactDOM.createRoot(rootElement);
    root.render(<App />);
    console.log("Render call complete");
  } catch (err) {
    console.error("Render error:", err);
    document.body.innerHTML = `<h1 style="color: red">Render Error: ${err.message}</h1>`;
  }
}
