from src.states.blogstate import BlogState
from langchain_core.messages import SystemMessage, HumanMessage
from src.states.blogstate import Blog


class BlogNode:
    """
    A class to represent he blog node
    """

    def __init__(self,llm):
        self.llm=llm

    
    def title_creation(self,state:BlogState):
        """
        create the title for the blog
        """

        if "topic" in state and state["topic"]:
            prompt="""You are an expert blog content writer. Generate ONE creative and SEO-friendly blog title for the topic: {topic}

IMPORTANT: Return ONLY the title text itself, nothing else. Do not include:
- Multiple title options
- Explanations or descriptions
- Bullet points or numbered lists
- Phrases like "Here are some options" or "Or you could use"

Just return a single, clean, compelling title."""
            
            sytem_message=prompt.format(topic=state["topic"])
            print(sytem_message)
            response=self.llm.invoke(sytem_message)
            print(response)
            return {"blog":{"title":response.content.strip()}}
        
    def content_generation(self,state:BlogState):
        if "topic" in state and state["topic"]:
            system_prompt = """You are an expert blog writer. Generate a comprehensive, well-structured blog post about {topic}.

The blog should include:
- An engaging introduction
- Clear section headings using markdown (##, ###)
- Detailed explanations with examples
- Bullet points or numbered lists where appropriate
- A strong conclusion

Use professional markdown formatting throughout. Make the content informative, engaging, and valuable to readers."""
            system_message = system_prompt.format(topic=state["topic"])
            response = self.llm.invoke(system_message)
            return {"blog": {"title": state['blog']['title'], "content": response.content}}
        

    def translation(self,state:BlogState):
        """
        Translate the blog content to the specified language
        """
        translation_prompt = """You are a professional translator. Translate the following blog content into {current_language} while preserving its meaning, tone, and formatting.
        Adapt cultural references and idioms appropriately for {current_language} readers.

        ORIGINAL_CONTENT:
        {blog_content}
        
        Return ONLY the translated content, nothing else."""
        blog_content = state['blog']['content']
        prompt_text = translation_prompt.format(current_language=state['current_language'], blog_content=blog_content)
        
        response = self.llm.invoke(prompt_text)
        return {"blog": {"title": state['blog']['title'], "content": response.content}}


    def route(self,state:BlogState):
        """
        Decide the route based on the current language
        """
        return {"current_language": state["current_language"]}
    
    def route_decision(self,state:BlogState):
        """
        Decide the route based on the current language
        """
        if state["current_language"]=="hindi":
            return "hindi"
        elif state["current_language"]=="telugu":
            return "telugu"
        else:
            return state["current_language"]