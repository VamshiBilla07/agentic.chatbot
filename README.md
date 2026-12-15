# ☕ Gemma 1B Agentic Chatbot — CoffeeForYou  
### An Offline-Friendly Agentic AI Chatbot using Google ADK + Gemma + LiteLLM

This project showcases a **lightweight agentic AI system built on Gemma 1B**, powered through **Google ADK** and an **Intent → Chat agent pipeline**.  
It is designed as a **fun, conversational café assistant ("CoffeeBot")** that understands user intent, responds naturally, recommends coffee based on mood, and handles simple order confirmations.

💡 **Demo-ready for offline inference setups using Gemma.**  
Runs efficiently on local machines using **Ollama + Gemma 1B**.

---

## 🚀 Features

### **✔ Agentic Architecture (Google ADK)**
Uses a clean two-agent pipeline:
1. **IntentAgent** — classifies user messages into:
   - greeting  
   - menu_request  
   - special_request  
   - mood_expression  
   - order_confirmation  
   - smalltalk / unknown  
2. **ChatAgent** — generates friendly, human-like café responses using embedded shop knowledge.

### **✔ Gemma 1B running locally**
Inference powered through:
- **Ollama**  
- **LiteLLM → ADK integration**  
- Fully local, privacy-friendly, offline-compatible

### **✔ RAG-like Static Knowledge**
Embedded menu + special items:
- Latte, Cappuccino, Mocha  
- Dopamine Desi Mocha  
- Garam Adrak Wali Kaapi  
- South Indian Filter Coffee  
- Shahi Rose Cold Coffee (Bestseller)

Mood-based auto recommendations:
- Happy → Shahi Rose Cold Coffee  
- Sad → Dopamine Desi Mocha  
- Tired → South Indian Filter Coffee  
- Sick → Garam Adrak Wali Kaapi  

### **✔ Natural Conversational Flow**
The bot:
- Greets warmly  
- Asks how the user is feeling  
- Suggests menu items  
- Responds with empathy  
- Recommends the perfect drink for the user's mood  
- Confirms orders only when appropriate  

### **✔ Extremely Lightweight**
No vector DB  
No embeddings  
No cloud computing  
⚡ Just **Gemma + ADK + Python**.

Prerequisites Setup

Ensure the following tools are ready on your system:

* **Python 3.8+**
* **Git**
* **Ollama:** Must be [installed and running](https://ollama.com/).
* **Gemma 3B Model:** Pull the model using the Ollama CLI:
    ```bash
    ollama pull gemma:3.1b
    ```

<img src="./images/output.png" alt="CoffeeBot Output Screenshot" width="700"/>
