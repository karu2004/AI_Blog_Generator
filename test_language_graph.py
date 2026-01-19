
from src.garphs.graph_builder import GraphBuilder
from src.llms.groqllm import GroqLLM
import logging

# Setup basic logging
logging.basicConfig(level=logging.INFO)

def test_language_routing():
    print("Initializing LLM...")
    try:
        groq_llm = GroqLLM()
        llm = groq_llm.get_llm()
    except Exception as e:
        print(f"Failed to initialize LLM: {e}")
        return

    print("Initializing GraphBuilder...")
    builder = GraphBuilder(llm)
    
    # Test cases
    languages = ["english", "telugu", "hindi", "spanish"] # Spanish to test unknown language
    topic = "Artificial Intelligence"

    for lang in languages:
        print(f"\n--- Testing language: {lang} ---")
        try:
            # Note: app.py uses language.lower()
            graph = builder.setup_graph(usecase="language")
            state = graph.invoke({"topic": topic, "current_language": lang})
            print(f"Result for {lang}:")
            # Just print the keys to see if it finished successfully and maybe the content snippet
            if "blog" in state:
                print(f"Title: {state['blog'].get('title')}")
                content = state['blog'].get('content', '')
                print(f"Content length: {len(content)}")
                print(f"Content snippet: {content[:100]}...")
            else:
                print("No blog in state.")
                print(state)
        except Exception as e:
            print(f"Error testing {lang}: {e}")

if __name__ == "__main__":
    test_language_routing()
