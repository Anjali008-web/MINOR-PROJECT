# 🛒 Smart Shopping Assistant

A beginner-friendly **Agentic AI** application that helps you find the best products
within your budget — powered by **Google Gemini 2.5 Flash** and built with **Python + Streamlit**.

---

## ✨ What Is Agentic AI?

Instead of one big AI doing everything, this app uses **four specialised AI agents** that
work together in a pipeline:

```
User Input
    ↓
💰 Budget Agent        → splits your budget across product categories
    ↓
🔍 Product Search Agent → finds real products within each sub-budget
    ↓
⚖️  Comparison Agent    → compares products on price, features & reviews
    ↓
🏆 Recommendation Agent → picks the best combo & explains every choice
    ↓
Final Result + saved to history
```

---

## 📁 Project Structure

```
smart-shopping-assistant/
├── app.py            ← Streamlit UI & agent orchestration
├── agents.py         ← The four AI agents
├── database.py       ← SQLite search history
├── config.py         ← API key loader
├── requirements.txt  ← Python dependencies
├── .env              ← Your Gemini API key (never share this!)
└── README.md         ← This file
```

---

## 🚀 Quick Start

### Step 1 — Prerequisites

- Python **3.9+** installed ([download](https://www.python.org/downloads/))
- A free **Google Gemini API key** ([get one here](https://aistudio.google.com/app/apikey))

### Step 2 — Install Dependencies

Open your terminal inside the `smart-shopping-assistant/` folder and run:

```bash
pip install -r requirements.txt
```

### Step 3 — Add Your API Key

Open the `.env` file and replace `your_api_key_here`:

```
GEMINI_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

### Step 4 — Run the App

```bash
streamlit run app.py
```

The app will open automatically in your browser at **http://localhost:8501**

---

## 🎮 How to Use

1. Enter your **budget** (e.g. `5000`)
2. Type the **products** you want (e.g. `Gaming headphones, Mechanical keyboard`)
3. Click **"Find Best Products"**
4. Watch each agent work step by step
5. See the final recommendation with prices and reasons
6. All searches are saved — view them in **Search History**

---

## 🛠️ Tech Stack

| Layer      | Technology                  |
|------------|-----------------------------|
| Language   | Python 3.9+                 |
| Frontend   | Streamlit                   |
| AI Model   | Google Gemini 2.5 Flash     |
| Database   | SQLite (built into Python)  |
| Env Vars   | python-dotenv               |

---

## ❓ Troubleshooting

| Problem | Solution |
|---------|----------|
| `GEMINI_API_KEY not found` | Make sure `.env` exists and has your key |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again |
| Slow responses | Gemini 2.5 Flash can take 10–30 s per agent — this is normal |
| `ResourceExhausted` error | You've hit the free-tier rate limit — wait a minute and retry |

---

## 📄 License

Free to use and modify for learning purposes.
