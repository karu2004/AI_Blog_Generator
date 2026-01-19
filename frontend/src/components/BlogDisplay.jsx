import React from 'react';
import ReactMarkdown from 'react-markdown';

const BlogDisplay = ({ blogData }) => {
    if (!blogData) return null;

    // Structure of data from backend based on app.py: {"data": state}
    // And state from blog_node.py returns: {"blog": {"title": ..., "content": ...}}
    // So usually response.data is passed here.
    // Let's assume the prop blogData is the 'data' part of the response: { "topic": "...", "blog": { "title": "...", "content": "..." } }

    const { blog } = blogData;

    if (!blog) return null;

    return (
        <div className="blog-display">
            <h1 className="blog-title">{blog.title}</h1>
            <div className="blog-content">
                <ReactMarkdown>{blog.content}</ReactMarkdown>
            </div>
        </div>
    );
};

export default BlogDisplay;
