from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI
from typing import TypedDict
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=os.getenv("GEMINI_API_KEY"))

class ContentState(TypedDict):
    name: str
    strategy: str
    platform: str
    score: int
    script: str
    analysis: str
    suggestions: str
    report: str

def analyze_content(state: ContentState):
    prompt = f"""
    Review this content strategy and script if provided for {state['platform']}:
    {state['strategy']} Script: {state['script']}
    Score it from 1 to 10 based on current market trends and best practices on instagram, facebook, and other
    social media platforms. Reply in the exact format:
    Score: [number]
    Analysis: [brief analysis of the strategy]
    Suggestions: [3 specific suggestions to improve the strategy]
    """
    response = llm.invoke(prompt)
    content = response.content

    lines = content.strip().split('\n')
    score = int(float(lines[0].replace("Score:", "").strip()))
    analysis = lines[1].replace("Analysis:", "").strip()
    suggestions = lines[2].replace("Suggestions:", "").strip()
    return {"score": score, "analysis": analysis, "suggestions": suggestions}


def route_content(state: ContentState):
    if state["score"] >= 8:
        return "approve"
    else:
        return "reject"
    
    
def approve_content(state: ContentState):
    prompt = f"""
    Write an approval message for {state['name']}'s content strategy for {state['platform']}.
    The strategy scored {state['score']}/10.
    Analysis: {state['analysis']}
    Scope of improvement: {state['suggestions']}

    Keep it encouraging and professional.
    """

    response = llm.invoke(prompt)
    return {"report": response.content}


def reject_content(state: ContentState):
    prompt = f"""
    Write a rejection message for {state['name']}'s content strategy for {state['platform']}.
    The strategy scored {state['score']}/10 which is below the required threshold.
    Analysis: {state['analysis']}
    Detailed improvement plan needed: {state['suggestions']}

    Be constructive but clear about why it was rejected and what needs to change.
    """

    response = llm.invoke(prompt)
    return {"report": response.content}

graph = StateGraph(ContentState)
graph.add_node("analyze", analyze_content)
graph.add_node("approve", approve_content)
graph.add_node("reject", reject_content)
graph.set_entry_point("analyze")
graph.add_conditional_edges(
    "analyze",
    route_content,{
        "approve": "approve",
        "reject": "reject"
    }
)
graph.add_edge("approve", END)
graph.add_edge("reject", END)

app = graph.compile()




