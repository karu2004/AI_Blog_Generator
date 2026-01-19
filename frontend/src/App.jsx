import React, { useState } from 'react';
import './App.css';
import BlogForm from './components/BlogForm';
import BlogDisplay from './components/BlogDisplay';
import { generateBlog } from './services/api';

function App() {
  const [blogData, setBlogData] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleGenerate = async (topic, language) => {
    setIsLoading(true);
    setError(null);
    setBlogData(null);

    try {
      const data = await generateBlog(topic, language);
      console.log("API Response:", data);

      // The API returns structured data. Based on app.py: return {"data":state}
      // state typically has the "blog" key. 
      // So we expect data.data to contain the blog object.

      if (data && data.data) {
        setBlogData(data.data);
      } else {
        // Fallback if structure is slightly different
        setBlogData(data);
      }

    } catch (err) {
      console.error(err);
      setError("Failed to generate blog. Please try again.");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header className="app-header">
        <h1>✨ AI Blog Generator</h1>
        <p>Create engaging content in seconds</p>
      </header>

      <main className="app-main">
        <BlogForm onGenerate={handleGenerate} isLoading={isLoading} />

        {error && <div className="error-message">{error}</div>}

        {blogData && <BlogDisplay blogData={blogData} />}
      </main>

      <footer className="app-footer">
        <p>Powered by Agentic AI & Groq</p>
      </footer>
    </div>
  );
}

export default App;
