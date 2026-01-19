import React, { useState } from 'react';

const BlogForm = ({ onGenerate, isLoading }) => {
    const [topic, setTopic] = useState('');
    const [language, setLanguage] = useState('English');

    const handleSubmit = (e) => {
        e.preventDefault();
        if (topic.trim()) {
            onGenerate(topic, language);
        }
    };

    return (
        <div className="blog-form-container">
            <form onSubmit={handleSubmit} className="blog-form">
                <div className="input-group">
                    <label htmlFor="topic">What would you like to write about?</label>
                    <input
                        type="text"
                        id="topic"
                        value={topic}
                        onChange={(e) => setTopic(e.target.value)}
                        placeholder="e.g., The Future of AI, Healthy Eating Habits..."
                        disabled={isLoading}
                        autoFocus
                    />
                </div>

                <div className="input-group">
                    <label htmlFor="language">Select Language:</label>
                    <select
                        id="language"
                        value={language}
                        onChange={(e) => setLanguage(e.target.value)}
                        disabled={isLoading}
                        className="language-select"
                    >
                        <option value="English">English</option>
                        <option value="Hindi">Hindi</option>
                        <option value="Telugu">Telugu</option>
                    </select>
                </div>

                <button type="submit" disabled={isLoading || !topic.trim()} className="generate-btn">
                    {isLoading ? (
                        <span className="loader">Generating...</span>
                    ) : (
                        "Generate Blog Post"
                    )}
                </button>
            </form>
        </div>
    );
};

export default BlogForm;
