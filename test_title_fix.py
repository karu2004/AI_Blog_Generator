"""
Test the improved title generation
"""
from src.llms.groqllm import GroqLLM
from src.nodes.blog_node import BlogNode

def test_title_generation():
    print("Testing improved title generation...")
    
    groq_llm = GroqLLM()
    llm = groq_llm.get_llm()
    
    blog_node = BlogNode(llm)
    
    # Test with a simple state
    state = {"topic": "Artificial Intelligence"}
    
    result = blog_node.title_creation(state)
    
    print("\n" + "="*60)
    print("RESULT:")
    print("="*60)
    print(f"Title: {result['blog']['title']}")
    print("="*60)
    
    # Check if title is clean (no multiple options)
    title = result['blog']['title']
    if '\n' in title or 'Or' in title or '*' in title or 'Here are' in title.lower():
        print("\n⚠️ WARNING: Title still contains multiple options or formatting")
    else:
        print("\n✓ SUCCESS: Title is clean and concise!")

if __name__ == "__main__":
    test_title_generation()
