🚀 AutoStream AI Agent

Social-to-Lead Agentic Workflow.

---

📌 Overview

This project implements a Conversational AI Agent for a fictional SaaS product AutoStream, designed to convert user conversations into qualified leads.

The system uses an agentic workflow powered by LangGraph, combining intent detection, retrieval-based responses, and controlled tool execution to simulate a real-world AI assistant.

---

🎯 Key Features

- ✅ Intent Detection
Classifies user input into:

   - Greeting
   - Product/Pricing Inquiry
   - High-Intent Lead

- ✅ RAG (Retrieval-Augmented Generation)
Retrieves accurate information from a local knowledge base:

   - Pricing plans
   - Features
   - Policies

- ✅ Agentic Workflow (LangGraph)
Uses a state machine to:

   - Route user queries
   - Manage conversation flow
   - Control execution steps

- ✅ Lead Capture Tool

   - Collects: Name, Email, Platform
   - Executes only after all inputs are provided

- ✅ Multi-turn Conversation Support
Maintains user context across multiple steps

---

🧠 Architecture

This project uses LangGraph to model the agent as a state-driven workflow.

Flow:

User Input → Intent Detection → Conditional Routing
→ (Greeting / RAG Response / Lead Collection) → Tool Execution

- Intent Node: Classifies user intent
- RAG Node: Retrieves relevant knowledge
- Lead Node: Initiates data collection
- Tool Execution: Captures lead after validation

This architecture ensures:

- Structured reasoning
- Controlled execution
- Clear separation of logic

---

🛠️ Tech Stack

- Language: Python
- Framework: LangGraph
- Vector Store: FAISS
- Embeddings: Lightweight (FakeEmbeddings)
- UI (Optional): Streamlit

---

▶️ How to Run Locally

1. Clone the repository

git clone https://github.com/Muthahir098/autostream-ai-agent.git
cd autostream-ai-agent

2. Install dependencies

pip install -r requirements.txt

3. Run the agent

python app.py

(Optional) Run UI

python -m streamlit run ui.py

---

🧪 Sample Interaction

You: Hi  
Agent: Hey 👋 How can I help you today?

You: Tell me about pricing  
Agent: 💡 Here’s what you need to know:
• Basic Plan costs $29/month with 10 videos and 720p resolution  
• Pro Plan costs $79/month with unlimited videos, 4K resolution and AI captions  

You: I want to try Pro plan  
Agent: Awesome! 🚀 To get you started, please share your name, email, and platform.

---

🔧 Tool Execution

The system triggers lead capture only after collecting all required inputs:

def mock_lead_capture(name, email, platform):
    print(f"Lead captured successfully: {name}, {email}, {platform}")

---

📱 WhatsApp Integration (Concept)

This agent can be integrated with WhatsApp using Meta WhatsApp Cloud API:

1. User message received via webhook
2. Backend processes input through agent
3. Response sent via WhatsApp API
4. User state stored in Redis / DB for persistence

---

🎥 Demo

The demo demonstrates:

- Pricing query handling
- Intent detection
- Lead capture workflow
- Successful tool execution

---

🏆 Highlights

- ✔ Agentic workflow using LangGraph
- ✔ Clean separation of logic (intent, RAG, tools)
- ✔ Stable and error-free implementation
- ✔ Real-world system design approach

---

📌 Conclusion

This project showcases how conversational AI can be structured as a workflow-driven agent, enabling reliable decision-making, accurate responses, and seamless lead conversion.

---

👨‍💻 Author

Muthahir khan
