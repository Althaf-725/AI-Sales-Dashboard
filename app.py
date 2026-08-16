import streamlit as st
import pandas as pd
import plotly.express as px

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="AI Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------- SKY BLUE GLASSMORPHISM STYLING ----------
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #74ebd5 0%, #4facfe 45%, #00c6fb 100%);
        background-attachment: fixed;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    h1, h2, h3, p, .stCaption, label {
        color: #ffffff !important;
        text-shadow: 0 1px 3px rgba(0,0,0,0.15);
    }

    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.25);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid rgba(255, 255, 255, 0.4);
        border-radius: 22px;
        padding: 22px;
        box-shadow: 0 8px 32px rgba(0, 120, 200, 0.15);
    }

    [data-testid="stMetricValue"] {
        color: #ffffff !important;
    }

    [data-testid="stMetricLabel"] {
        color: rgba(255, 255, 255, 0.9) !important;
    }

    [data-testid="stExpander"] {
        background: rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.35);
        border-radius: 20px;
    }

    [data-testid="stFileUploader"] {
        background: rgba(255, 255, 255, 0.2);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.35);
        border-radius: 20px;
        padding: 15px;
    }

    [data-testid="stSidebar"] {
        background: rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(18px);
        -webkit-backdrop-filter: blur(18px);
        border-right: 1px solid rgba(255, 255, 255, 0.3);
    }

    /* Chart containers: white glass card with rounded corners */
    div[data-testid="stVerticalBlock"] > div:has(> div[data-testid="stPlotlyChart"]) {
        background: rgba(255, 255, 255, 0.85);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.6);
        border-radius: 24px;
        padding: 14px;
        box-shadow: 0 8px 28px rgba(0, 80, 160, 0.18);
    }

    .stButton > button {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        color: white;
        border: none;
        border-radius: 14px;
        padding: 10px 24px;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(0, 180, 255, 0.4);
        transition: all 0.3s ease;
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 180, 255, 0.6);
    }

    [data-testid="stAlert"] {
        backdrop-filter: blur(10px);
        border-radius: 16px;
    }

    @media (max-width: 768px) {
        [data-testid="stMetric"] {
            padding: 14px;
        }
        h1 {
            font-size: 1.6rem !important;
        }
    }
</style>
""", unsafe_allow_html=True)

# ---------- CHART THEME HELPER ----------
def style_chart(fig):
    """Apply a white-glass background with black/grey text to any Plotly chart."""
    fig.update_layout(
        plot_bgcolor="rgba(255,255,255,0)",
        paper_bgcolor="rgba(255,255,255,0)",
        font=dict(color="#333333", size=13),
        title_font=dict(color="#1a1a1a", size=16),
        legend=dict(font=dict(color="#333333")),
        margin=dict(t=45, b=20, l=10, r=10)
    )
    fig.update_xaxes(color="#555555", gridcolor="rgba(0,0,0,0.08)")
    fig.update_yaxes(color="#555555", gridcolor="rgba(0,0,0,0.08)")
    return fig

st.title("📊 AI Sales Dashboard")
st.caption("Upload any sales CSV to get instant KPIs, charts, and AI-powered business insights.")

uploaded_file = st.file_uploader("Upload your sales CSV", type=["csv"])

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file, encoding='utf-8')
    except UnicodeDecodeError:
        uploaded_file.seek(0)
        df = pd.read_csv(uploaded_file, encoding='latin-1')
    except Exception as e:
        st.error(f"Could not read this file. Please upload a valid CSV. Error: {e}")
        st.stop()

    if df.empty or len(df.columns) == 0:
        st.error("This CSV appears to be empty. Please upload a file with data.")
        st.stop()

    st.success(f"✅ File uploaded successfully! ({len(df)} rows, {len(df.columns)} columns)")

    with st.expander("📄 Preview raw data"):
        st.dataframe(df.head())

    column_patterns = {
        'date': ['date', 'order_date', 'invoice_date', 'orderdate'],
        'sales': ['sales', 'revenue', 'amount', 'total'],
        'profit': ['profit', 'margin'],
        'region': ['region', 'state', 'territory'],
        'category': ['category', 'product_category', 'productline'],
        'quantity': ['quantity', 'qty', 'quantityordered'],
        'product': ['product', 'productname', 'item', 'sku']
    }

    detected = {}
    for field, keywords in column_patterns.items():
        for col in df.columns:
            if col.lower().replace(" ", "").replace("_", "") in [k.replace("_", "") for k in keywords]:
                detected[field] = col
                break

    with st.expander("🔎 Column mapping (auto-detected, click to adjust)"):
        st.caption("We guessed which column is which — correct anything that looks wrong.")

        final_mapping = {}
        map_col1, map_col2 = st.columns(2)
        fields = list(column_patterns.keys())

        for i, field in enumerate(fields):
            guess = detected.get(field, None)
            options = ["-- None --"] + list(df.columns)
            default_index = options.index(guess) if guess in options else 0

            target_col = map_col1 if i % 2 == 0 else map_col2
            selected = target_col.selectbox(
                f"'{field}' column",
                options,
                index=default_index,
                key=field
            )
            if selected != "-- None --":
                final_mapping[field] = selected

    # ---------- FILTERS ----------
    st.sidebar.header("🔧 Filters")

    filtered_df = df.copy()

    if 'date' in final_mapping:
        date_col = final_mapping['date']
        filtered_df[date_col] = pd.to_datetime(filtered_df[date_col], errors='coerce')
        min_date = filtered_df[date_col].min()
        max_date = filtered_df[date_col].max()

        if pd.notna(min_date) and pd.notna(max_date):
            date_range = st.sidebar.date_input(
                "Date range",
                value=(min_date, max_date),
                min_value=min_date,
                max_value=max_date
            )
            if isinstance(date_range, tuple) and len(date_range) == 2:
                filtered_df = filtered_df[
                    (filtered_df[date_col] >= pd.Timestamp(date_range[0])) &
                    (filtered_df[date_col] <= pd.Timestamp(date_range[1]))
                ]
        else:
            st.sidebar.warning("Date column has no valid dates to filter.")

    if 'region' in final_mapping:
        region_col = final_mapping['region']
        all_regions = sorted(df[region_col].dropna().unique().tolist())
        if all_regions:
            selected_regions = st.sidebar.multiselect("Region", all_regions, default=all_regions)
            filtered_df = filtered_df[filtered_df[region_col].isin(selected_regions)]

    if 'category' in final_mapping:
        category_col = final_mapping['category']
        all_categories = sorted(df[category_col].dropna().unique().tolist())
        if all_categories:
            selected_categories = st.sidebar.multiselect("Category", all_categories, default=all_categories)
            filtered_df = filtered_df[filtered_df[category_col].isin(selected_categories)]

    df = filtered_df

    if df.empty:
        st.warning("No data matches the selected filters. Try widening your filter selection.")
        st.stop()

    # ---------- DASHBOARD ----------
    st.divider()
    st.header("📈 Dashboard")

    trend_data = None
    top_products = None

    if 'sales' in final_mapping:
        sales_col = final_mapping['sales']
        df[sales_col] = pd.to_numeric(df[sales_col], errors='coerce')

        if df[sales_col].notna().sum() == 0:
            st.error(f"The '{sales_col}' column doesn't contain valid numeric values. Please check your column mapping.")
            st.stop()

        total_sales = df[sales_col].sum()
        total_orders = len(df)
        avg_order = total_sales / total_orders if total_orders > 0 else 0

        col1, col2, col3 = st.columns(3)
        col1.metric("💰 Total Revenue", f"₹{total_sales:,.0f}")
        col2.metric("🧾 Total Orders", f"{total_orders:,}")
        col3.metric("📊 Avg Order Value", f"₹{avg_order:,.0f}")

        st.write("")

        chart_row1_col1, chart_row1_col2 = st.columns(2)

        if 'region' in final_mapping:
            region_col = final_mapping['region']
            region_data = df.groupby(region_col)[sales_col].sum().reset_index()
            fig1 = px.bar(
                region_data, x=region_col, y=sales_col, title="Revenue by Region",
                color_discrete_sequence=["#4facfe"]
            )
            fig1.update_traces(marker_cornerradius=15)
            fig1 = style_chart(fig1)
            chart_row1_col1.plotly_chart(fig1, use_container_width=True)

        if 'category' in final_mapping:
            category_col = final_mapping['category']
            category_data = df.groupby(category_col)[sales_col].sum().reset_index()
            fig2 = px.pie(
                category_data, names=category_col, values=sales_col, title="Sales by Category",
                color_discrete_sequence=px.colors.sequential.Blues_r,
                hole=0.45
            )
            fig2 = style_chart(fig2)
            chart_row1_col2.plotly_chart(fig2, use_container_width=True)

        chart_row2_col1, chart_row2_col2 = st.columns(2)

        if 'date' in final_mapping:
            date_col = final_mapping['date']
            trend_df = df.copy()
            trend_df[date_col] = pd.to_datetime(trend_df[date_col], errors='coerce')
            trend_df = trend_df.dropna(subset=[date_col])
            if not trend_df.empty:
                trend_data = trend_df.groupby(trend_df[date_col].dt.to_period("M"))[sales_col].sum().reset_index()
                trend_data[date_col] = trend_data[date_col].astype(str)
                fig3 = px.area(
                    trend_data, x=date_col, y=sales_col, title="Sales Trend Over Time", markers=True,
                    color_discrete_sequence=["#00b4d8"]
                )
                fig3.update_traces(
                    line_shape="spline",
                    line=dict(width=3.5, smoothing=1.3),
                    fillcolor="rgba(0,180,216,0.15)"
                )
                fig3 = style_chart(fig3)
                chart_row2_col1.plotly_chart(fig3, use_container_width=True)

        if 'product' in final_mapping:
            product_col = final_mapping['product']
            top_products = df.groupby(product_col)[sales_col].sum().reset_index().sort_values(sales_col, ascending=False).head(5)
            fig4 = px.bar(
                top_products, x=sales_col, y=product_col, orientation='h', title="Top 5 Products by Revenue",
                color_discrete_sequence=["#0288d1"]
            )
            fig4.update_traces(marker_cornerradius=15)
            fig4 = style_chart(fig4)
            chart_row2_col2.plotly_chart(fig4, use_container_width=True)
    else:
        st.warning("Sales column not mapped. Please select it above to see the dashboard.")

    # ---------- AI INSIGHTS ----------
    st.divider()
    st.header("🤖 AI Insights")
    st.caption("Let AI read your dashboard numbers and generate business recommendations.")

    if 'sales' in final_mapping and st.button("✨ Generate AI Insights", type="primary"):
        from google import genai

        summary_text = f"Total Revenue: {total_sales:.0f}\n"
        summary_text += f"Total Orders: {total_orders}\n"

        if 'region' in final_mapping:
            summary_text += f"\nRevenue by Region:\n{region_data.to_string(index=False)}\n"

        if 'category' in final_mapping:
            summary_text += f"\nRevenue by Category:\n{category_data.to_string(index=False)}\n"

        if trend_data is not None:
            summary_text += f"\nMonthly Sales Trend:\n{trend_data.to_string(index=False)}\n"

        if top_products is not None:
            summary_text += f"\nTop 5 Products:\n{top_products.to_string(index=False)}\n"

        try:
            client = genai.Client(api_key=st.secrets["GOOGLE_API_KEY"])

            with st.spinner("Generating insights..."):
                response = client.models.generate_content(
                    model="gemini-3.6-flash",
                    contents=(
                        "You are a business analyst. Based on this sales data summary, do two things:\n"
                        "1. Start with one line labeled 'KEY INSIGHT:' naming the single most important finding "
                        "(e.g. which chart/metric matters most and why).\n"
                        "2. Then give 3-4 short, specific, actionable business insights in bullet points.\n\n"
                        f"{summary_text}"
                    )
                )

            st.markdown(response.text)

        except KeyError:
            st.error("Google API key not found. Please add GOOGLE_API_KEY to your secrets.toml file.")
        except Exception as e:
            st.error(f"Could not generate insights right now. Please try again. ({e})")
else:
    st.info("👆 Upload a CSV file to get started.")