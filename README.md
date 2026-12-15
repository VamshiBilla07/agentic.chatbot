# ☕ CoffeeChatAgent — CoffeeForYou

An agentic café assistant (**CoffeeBot**) built with **Google Agent Development Kit (ADK)** and **Gemini (`gemini-3.5-flash-lite`)**.  
It uses a two-step **Intent → Chat** sequential agent pipeline to understand user intent, respond empathetically to moods, recommend drinks from the café menu, and handle order confirmations.

---

## 🧠 Agentic Architecture

`CoffeeChatAgent` is a `SequentialAgent` defined in [`agent2/agent.py`](agent2/agent.py) that runs two `LlmAgent` sub-agents in order:

1. **IntentAgent** (`output_key="intent"`)  
   Classifies each user message into a single-token intent:
   - `greeting`
   - `menu_request`
   - `special_request`
   - `mood_expression`
   - `order_confirmation`
   - `smalltalk` / `unknown`

2. **ChatAgent** (`output_key="chat_reply"`)  
   Reads the detected `intent` and responds as **CoffeeBot** using the embedded shop knowledge and behavior rules in [`agent2/instruction.py`](agent2/instruction.py).

---

## 📋 Menu & Mood Recommendations

### Menu (`CoffeeForYou`)
- **Latte** — Rs.250
- **Cappuccino** — Rs.250
- **Mocha** — Rs.300
- **Dopamine Desi Mocha** — Rs.300
- **Garam Adrak Wali Kaapi** — Rs.250
- **South Indian Filter Coffee** — Rs.200
- **Shahi Rose Cold Coffee** — Rs.350 *(Bestseller & Today's Special)*

### Mood-Based Recommendations
| Mood | Recommended Drink |
| :--- | :--- |
| Happy | Shahi Rose Cold Coffee |
| Sad | Dopamine Desi Mocha |
| Tired | South Indian Filter Coffee |
| Sick | Garam Adrak Wali Kaapi |

---

## 📁 Project Structure

```text
agentic-chatbot adk/
├── agent2/
│   ├── __init__.py        # Exposes agent module for ADK
│   ├── agent.py           # IntentAgent, ChatAgent, and CoffeeChatAgent (SequentialAgent)
│   ├── instruction.py     # Shop menu, mood map, and agent instructions
│   └── .env               # Local Gemini API key (gitignored)
├── images/
│   └── output.png         # ADK Dev UI conversation screenshot
├── requirement.txt        # Python dependencies
├── start_agent.bat        # Windows one-click launcher for ADK Web UI
└── README.md
```

---

## ⚙️ Setup & Run Locally (Windows)

### 1. Prerequisites
- **Python 3.10+**
- A **Google Gemini API Key** from [Google AI Studio](https://aistudio.google.com/)

### 2. Create Virtual Environment & Install Dependencies
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirement.txt
```

### 3. Configure Your Gemini API Key
Create `agent2/.env` with:
```env
GOOGLE_GENAI_USE_VERTEXAI=FALSE
GOOGLE_API_KEY=your_gemini_api_key_here
```

### 4. Start the ADK Web UI
Run via PowerShell:
```powershell
.\.venv\Scripts\python.exe -m google.adk.cli web
```
Or double-click **`start_agent.bat`**.

Then open **`http://127.0.0.1:8000`** in your browser and select **`agent2`**.

---

## 📸 Output

<img src="./images/output.png" alt="CoffeeChatAgent ADK Dev UI Screenshot" width="800"/>
