from graph_agent import graph
from lead_tool import mock_lead_capture

def chat():
    print("🚀 AutoStream LangGraph Agent Started!\n")

    name = None
    email = None
    platform = None

    while True:
        user_input = input("You: ")

        state = {
            "user_input": user_input,
            "intent": "",
            "response": "",
            "name": name,
            "email": email,
            "platform": platform
        }

        result = graph.invoke(state)

        print("Agent:", result["response"])

        if result["intent"] == "high_intent":
            name = input("Enter name: ")
            email = input("Enter email: ")
            platform = input("Enter platform: ")

            mock_lead_capture(name, email, platform)

            print("Agent: 🎉 Thanks! Our team will reach out shortly.")


if __name__ == "__main__":
    chat()