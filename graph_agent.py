from typing import TypedDict
from langgraph.graph import StateGraph, END
from intent import detect_intent
from rag import get_rag_response
from lead_tool import mock_lead_capture


class AgentState(TypedDict):
    user_input: str
    intent: str
    response: str
    name: str
    email: str
    platform: str


def intent_node(state):
    intent = detect_intent(state["user_input"])
    return {**state, "intent": intent}


def greeting_node(state):
    return {**state, "response": "Hey 👋 How can I help you today?"}


def rag_node(state):
    answer = get_rag_response(state["user_input"])
    return {**state, "response": answer}


def lead_node(state):
    return {
        **state,
        "response": "Awesome! 🚀 To get you started, please share your name, email, and platform."
    }


def route(state):
    if state["intent"] == "greeting":
        return "greeting"
    elif state["intent"] == "pricing":
        return "rag"
    elif state["intent"] == "high_intent":
        return "lead"
    return "rag"


builder = StateGraph(AgentState)

builder.add_node("intent", intent_node)
builder.add_node("greeting", greeting_node)
builder.add_node("rag", rag_node)
builder.add_node("lead", lead_node)

builder.set_entry_point("intent")

builder.add_conditional_edges("intent", route, {
    "greeting": "greeting",
    "rag": "rag",
    "lead": "lead"
})

builder.add_edge("greeting", END)
builder.add_edge("rag", END)
builder.add_edge("lead", END)

graph = builder.compile()