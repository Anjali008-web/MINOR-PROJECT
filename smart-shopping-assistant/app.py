"""
app.py
------
Main Streamlit application for the Smart Shopping Assistant.

Workflow:
  User Input → Budget Agent → Product Search Agent
             → Comparison Agent → Recommendation Agent → Save to DB
"""

import streamlit as st
from database import init_db, save_search, get_history, clear_history
from agents import BudgetAgent, ProductSearchAgent, ComparisonAgent, RecommendationAgent

# ── Page configuration ──────────────────────────────────────────────────────
st.set_page_config(
    page_title="Smart Shopping Assistant",
    page_icon="🛒",
    layout="wide",
)

# Initialise the SQLite database (safe to call every run)
init_db()

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .stApp { background-color: #f0f4f8; }

    .agent-card {
        background: white;
        border-radius: 12px;
        padding: 20px 24px;
        margin-bottom: 16px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        border-left: 5px solid #4f8ef7;
    }

    .budget-card    { border-left-color: #f7b731; }
    .search-card    { border-left-color: #20bf6b; }
    .compare-card   { border-left-color: #45aaf2; }
    .recommend-card { border-left-color: #fc5c65; }
</style>
""", unsafe_allow_html=True)


# ── Header ───────────────────────────────────────────────────────────────────
st.markdown("# 🛒 Smart Shopping Assistant")
st.markdown(
    "**Powered by Google Gemini AI** — Four specialised AI agents work together "
    "to find the best products within your budget."
)
st.divider()


# ── Sidebar: API Key input ────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🔑 Setup")
    st.markdown(
        "Paste your **Gemini API key** below.\n\n"
        "Get a free key at:\n"
        "[aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)"
    )

    # password=True hides the key visually
    api_key_input = st.text_input(
        "Gemini API Key",
        type="password",
        placeholder="AIzaSy...",
        help="Your key is never stored — it's only used for this session.",
    )

    if api_key_input:
        st.success("✅ API key entered!")
    else:
        st.warning("⚠️ Please enter your API key to start.")

    st.divider()
    st.markdown("### ℹ️ How Agentic AI works")
    st.markdown("""
| # | Agent | Role |
|---|-------|------|
| 1 | 💰 Budget | Splits your budget |
| 2 | 🔍 Search | Finds products |
| 3 | ⚖️ Compare | Ranks them |
| 4 | 🏆 Recommend | Picks the best |
""")


# ── Block the main UI until the key is provided ───────────────────────────────
if not api_key_input or not api_key_input.strip():
    st.info("👈  **Enter your Gemini API key in the left sidebar to get started.**")
    st.stop()

# Use the key entered in the sidebar for all agent calls
api_key = api_key_input.strip()


# ── Input section ─────────────────────────────────────────────────────────────
st.markdown("### 📝 What are you looking for?")

col1, col2 = st.columns([1, 2])

with col1:
    budget_input = st.text_input(
        "💰 Your Budget (₹)",
        placeholder="e.g. 5000",
        help="Total amount in Indian Rupees.",
    )

with col2:
    products_input = st.text_area(
        "🛍️ Products You Want",
        placeholder="e.g. Gaming headphones, Mechanical keyboard",
        height=68,
        help="Comma-separated list of products.",
    )

find_button = st.button("🔍 Find Best Products", type="primary", use_container_width=True)

st.divider()


# ── Main workflow ─────────────────────────────────────────────────────────────
if find_button:

    if not budget_input.strip():
        st.warning("Please enter your budget.")
        st.stop()
    if not products_input.strip():
        st.warning("Please tell us what products you want.")
        st.stop()

    budget   = budget_input.strip()
    products = products_input.strip()

    st.markdown(f"## 🤖 AI Agents at Work — Budget: ₹{budget}")

    # ── Agent 1: Budget Agent ────────────────────────────────────────────
    with st.container():
        st.markdown('<div class="agent-card budget-card">', unsafe_allow_html=True)
        st.markdown("### 💰 Step 1 — Budget Agent")
        st.markdown("*Analysing your budget and planning the split…*")
        with st.spinner("Budget Agent thinking…"):
            try:
                budget_result = BudgetAgent(api_key).run(budget, products)
                st.success("✅ Budget split ready!")
                st.markdown(budget_result)
            except Exception as e:
                st.error(f"Budget Agent failed: {e}")
                st.stop()
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Agent 2: Product Search Agent ────────────────────────────────────
    with st.container():
        st.markdown('<div class="agent-card search-card">', unsafe_allow_html=True)
        st.markdown("### 🔍 Step 2 — Product Search Agent")
        st.markdown("*Finding the best products within your budget…*")
        with st.spinner("Product Search Agent searching…"):
            try:
                search_result = ProductSearchAgent(api_key).run(budget, products, budget_result)
                st.success("✅ Products found!")
                st.markdown(search_result)
            except Exception as e:
                st.error(f"Product Search Agent failed: {e}")
                st.stop()
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Agent 3: Comparison Agent ─────────────────────────────────────────
    with st.container():
        st.markdown('<div class="agent-card compare-card">', unsafe_allow_html=True)
        st.markdown("### ⚖️ Step 3 — Comparison Agent")
        st.markdown("*Comparing products on price, features, and value…*")
        with st.spinner("Comparison Agent analysing…"):
            try:
                comparison_result = ComparisonAgent(api_key).run(products, search_result)
                st.success("✅ Comparison done!")
                st.markdown(comparison_result)
            except Exception as e:
                st.error(f"Comparison Agent failed: {e}")
                st.stop()
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Agent 4: Recommendation Agent ────────────────────────────────────
    with st.container():
        st.markdown('<div class="agent-card recommend-card">', unsafe_allow_html=True)
        st.markdown("### 🏆 Step 4 — Recommendation Agent")
        st.markdown("*Selecting the best combination for you…*")
        with st.spinner("Recommendation Agent deciding…"):
            try:
                recommendation_result = RecommendationAgent(api_key).run(budget, products, comparison_result)
                st.success("✅ Recommendation ready!")
                st.markdown(recommendation_result)
            except Exception as e:
                st.error(f"Recommendation Agent failed: {e}")
                st.stop()
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Final summary ─────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("## 🎉 Final Recommendation")
    st.info(recommendation_result)

    # ── Save to database ──────────────────────────────────────────────────
    save_search(
        budget=f"₹{budget}",
        products=products,
        recommendation=recommendation_result[:500] + ("…" if len(recommendation_result) > 500 else ""),
    )
    st.toast("Search saved to history ✅", icon="💾")


# ── Search History ────────────────────────────────────────────────────────────
st.divider()
st.markdown("## 📜 Search History")

col_hist, col_clear = st.columns([5, 1])
with col_clear:
    if st.button("🗑️ Clear History", use_container_width=True):
        clear_history()
        st.rerun()

history = get_history(limit=8)

if not history:
    st.info("No searches yet. Run your first search above!")
else:
    for row in history:
        row_id, hist_budget, hist_products, hist_recommendation, hist_time = row
        with st.expander(f"🕒 {hist_time}  |  Budget: {hist_budget}  |  Products: {hist_products}"):
            st.markdown(hist_recommendation)
