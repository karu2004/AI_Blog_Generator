import axios from 'axios';

const API_URL = 'http://localhost:8000';

export const generateBlog = async (topic, language) => {
    try {
        // The backend expects json body with "topic" key
        const response = await axios.post(`${API_URL}/blogs`, {
            topic: topic,
            language: language === 'English' ? '' : language
        });
        return response.data;
    } catch (error) {
        console.error("Error generating blog:", error);
        throw error;
    }
};
