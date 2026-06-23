import sys
from pathlib import Path

library_path = str(Path(__file__).resolve().parent.parent / "src")
sys.path.insert(0, library_path)

print("Current library path:", library_path)
# print(f"System path: {sys.path}")

from agents.planner_agent import PlannerAgent
from agents.researcher_agent import ResearcherAgent   

def test_determine_theme():
    agent = PlannerAgent()

    # Test cases for different queries
    test_cases = {
        "What are the latest trends in stock market?": "finance",
        "How to improve health and wellness?": "healthcare",
        "What are the advancements in AI technology?": "ai",
        "What are the best practices in engineering?": "engineering",
        "Tell me about the stock market and AI.": "finance",  # Should prioritize finance
        "Health and AI are important.": "healthcare",  # Should prioritize healthcare
        "Engineering and Deep Learning are evolving.": "engineering",  # Should prioritize engineering
    }

    for query, expected_theme in test_cases.items():
        theme = agent.determine_theme(query)
        assert theme == expected_theme, f"Expected theme '{expected_theme}' but got '{theme}' for query '{query}'"
        print(f"Query: '{query}' | Expected Theme: '{expected_theme}' | Determined Theme: '{theme}'")
        
def test_plan(): 
    agent = PlannerAgent()

    # Test cases for different queries
    test_cases = {
        "What are the latest trends in stock market?": "finance",
        "How to improve health and wellness?": "healthcare",
        "What are the advancements in AI technology?": "ai",
        "What are the best practices in engineering?": "engineering",
    }

    for query, expected_theme in test_cases.items():
        plan = agent.plan(query)
        assert plan["theme"] == expected_theme, f"Expected theme '{expected_theme}' but got '{plan['theme']}' for query '{query}'"
        print(f"Query: '{query}' | Expected Theme: '{expected_theme}' | Plan: {plan}")  
        

        
if __name__ == "__main__":
    test_determine_theme()
    test_plan()