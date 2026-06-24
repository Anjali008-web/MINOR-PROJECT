"""
agents.py
---------
Contains the four AI agents that power the Smart Shopping Assistant.

Each agent accepts the Gemini API key directly so no .env file is needed.
The key is passed in from the Streamlit sidebar at runtime.
"""

import google.generativeai as genai

MODEL_NAME = "gemini-2.5-flash"


def _call_gemini(api_key: str, prompt: str) -> str:
    """Configure Gemini with the given key and return the response text."""
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(MODEL_NAME)
    response = model.generate_content(prompt)
    return response.text.strip()


# ─────────────────────────────────────────────────────────────────────────────
# 1. Budget Agent
# ─────────────────────────────────────────────────────────────────────────────

class BudgetAgent:
    """Splits the total budget wisely across all requested product categories."""

    def __init__(self, api_key: str):
        self.api_key = api_key

    def run(self, budget: str, products: str) -> str:
        prompt = f"""
You are a Budget Planning Agent helping a shopper in India.

The user has a total budget of {budget} rupees (₹) and wants to buy:
{products}

Your job:
1. List each product category the user wants.
2. Suggest a sensible budget split (in ₹) for each category.
3. Make sure the split NEVER exceeds the total budget.
4. Briefly explain your reasoning in 1-2 sentences.

Format your response clearly with headings for each product category.
Keep it concise and beginner-friendly.
"""
        return _call_gemini(self.api_key, prompt)


# ─────────────────────────────────────────────────────────────────────────────
# 2. Product Search Agent
# ─────────────────────────────────────────────────────────────────────────────

class ProductSearchAgent:
    """Suggests 2-3 real products per category within the allocated budget."""

    def __init__(self, api_key: str):
        self.api_key = api_key

    def run(self, budget: str, products: str, budget_split: str) -> str:
        prompt = f"""
You are a Product Search Agent helping a shopper in India.

Total budget: {budget} rupees (₹)
Products wanted: {products}
Budget allocation decided by the Budget Agent:
{budget_split}

Your job:
For EACH product category, suggest 2-3 real, popular products available in India
that fit within the allocated budget.

For each product provide:
- Product Name & Brand
- Estimated Price in ₹ (must stay within the allocated budget for that category)
- 3-4 key features

Format clearly with headings per category. Be factual and concise.
"""
        return _call_gemini(self.api_key, prompt)


# ─────────────────────────────────────────────────────────────────────────────
# 3. Comparison Agent
# ─────────────────────────────────────────────────────────────────────────────

class ComparisonAgent:
    """Compares and ranks the suggested products on multiple factors."""

    def __init__(self, api_key: str):
        self.api_key = api_key

    def run(self, products: str, product_options: str) -> str:
        prompt = f"""
You are a Product Comparison Agent helping a shopper in India.

The user wants: {products}

The following products were suggested:
{product_options}

Your job:
For EACH product category, compare the suggested products across:
- Price (value for money)
- Key Features
- Build Quality / Durability
- User Reviews / Reputation
- Overall ranking (1st, 2nd, 3rd)

Present the comparison as a clear table or structured list per category.
End each category with a "Winner" line showing the best pick and why.
Keep language simple and easy to understand.
"""
        return _call_gemini(self.api_key, prompt)


# ─────────────────────────────────────────────────────────────────────────────
# 4. Recommendation Agent
# ─────────────────────────────────────────────────────────────────────────────

class RecommendationAgent:
    """Picks the best product combination and confirms the total is within budget."""

    def __init__(self, api_key: str):
        self.api_key = api_key

    def run(self, budget: str, products: str, comparison_result: str) -> str:
        prompt = f"""
You are a Final Recommendation Agent helping a shopper in India.

Total budget: {budget} rupees (₹)
Products wanted: {products}

Here is the comparison analysis from the Comparison Agent:
{comparison_result}

Your job:
1. Select the BEST product from each category based on the comparison.
2. List the selected products with:
   - Product Name & Brand
   - Estimated Price in ₹
   - Top 3 reasons why this product was chosen
3. Show a TOTAL COST summary and confirm it is within the budget of {budget} ₹.
4. If the total exceeds the budget, adjust your picks and explain the change.
5. End with a short encouraging message for the buyer.

Format the output clearly with emojis for readability. Be warm and friendly.
"""
        return _call_gemini(self.api_key, prompt)
