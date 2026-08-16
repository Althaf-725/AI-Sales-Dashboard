📊 AI Sales Dashboard

An AI-powered sales analytics dashboard that turns any sales CSV into interactive insights — no fixed schema, no manual setup.

Show Image Show Image Show Image Show Image

🔗 Live Demo  ·  [📁http://localhost:8501/]

📸 Preview
<!-- Add a screenshot here: ![Dashboard Preview](screenshot.png) -->
✨ Features
Feature	Description
📁 Flexible CSV Upload	Works with any sales CSV — no fixed column names required
🔎 Smart Column Detection	Auto-detects Date, Sales, Region, Category, Product, and Quantity columns using keyword matching, with manual override for accuracy
🎛️ Interactive Filters	Slice data live by date range, region, and category
📈 Auto-Generated KPIs & Charts	Total revenue, order count, average order value, revenue by region, category breakdown, monthly sales trend, top 5 products
🤖 AI Business Insights	Google Gemini reads the aggregated data and generates a key insight plus actionable recommendations, on demand
🎨 Polished UI	Custom glassmorphism theme with responsive layout for desktop and mobile
🧠 Why This Project

Most portfolio dashboards are built around a single, fixed dataset. This one is designed to handle any sales CSV a user uploads — closer to how a real internal analytics tool would need to behave in production, including graceful handling of messy, incomplete, or inconsistently formatted data.

🛠️ Tech Stack
App Framework: Streamlit
Data Processing: Pandas
Visualization: Plotly
AI: Google Gemini API (google-genai)
Deployment: Streamlit Community Cloud

🏗️ How It Works
Upload — User uploads any sales CSV
Detect — App matches column names against known keyword patterns (e.g. sales, revenue, amount → Sales column)
Confirm — User reviews and corrects the auto-detected mapping via dropdowns
Filter — Sidebar filters (date, region, category) narrow the dataset
Visualize — KPIs and Plotly charts render from the filtered data
Analyze — On request, Gemini summarizes the data into a key insight and actionable recommendations
bash

# Clone the repository
git clone https://github.com/Althaf-725/AI-Sales-Dashboard.git
cd AI-Sales-Dashboard

# Set up a virtual environment
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # macOS/Linux

# Install dependencies
pip install -r requirements.txt

Create .streamlit/secrets.toml in the project root:

toml
GOOGLE_API_KEY = "AQ.Ab8RN6L6bh6-dctCHExgwAG0SSdow7v_tNLZfHBRH_9s-eaNtQ"

Run the app:

bash
streamlit run app.py
🔮 Future Improvements
 Support for Excel (.xlsx) file uploads
 User authentication and saved dashboards
 Period-over-period comparison view
 Conversational follow-up questions on the AI insights

👤 Author
Shaik Althaf Basha — Data Analyst
