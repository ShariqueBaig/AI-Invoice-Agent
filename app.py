import streamlit as st
import os
import pandas as pd
from dotenv import load_dotenv

# Load environment variables (force reload to pick up changes in .env)
# Load environment variables
load_dotenv(override=True)

st.set_page_config(page_title="Invoice AI Agent", page_icon="🧾", layout="wide")

# Custom CSS for styling
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
        border-radius: 8px;
        padding: 10px;
        border: none;
    }
    .stButton>button:hover {
        background-color: #45a049;
        color: white;
    }
    h1 {
        color: #1E3A8A;
        font-family: 'Helvetica Neue', sans-serif;
    }
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# Title and Header
col1, col2 = st.columns([1, 4])
with col1:
    st.write("## 🤖")
with col2:
    st.title("Internship AI Invoice Agent")
    st.caption("Automated Extraction & Accounting System")

# API Key Check (Silent)
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("🔑 API Key missing! Please add GEMINI_API_KEY to your .env file.")
    st.stop()
else:
    st.sidebar.success("✅ System Online")

# If the user typed a new key, let's use that (and maybe you'd want to save it, but for now just use it)
# The text_input `value` param handles the pre-filling from env.

from invoice_agent import InvoiceAgent
agent = InvoiceAgent(api_key)

st.write("Upload an invoice to process...")

# File uploader
uploaded_file = st.file_uploader("Choose an invoice image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    from PIL import Image
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Invoice", width="stretch")
    
    # Use session state to remember the data across reruns
    if "extracted_data" not in st.session_state:
        st.session_state.extracted_data = None
        
    if st.button("Process Invoice"):
        with st.spinner("AI Agent is working..."):
            data = agent.analyze_invoice(image)
            st.session_state.extracted_data = data
            
    # Display results if data exists in session state
    if st.session_state.extracted_data:
        data = st.session_state.extracted_data
        
        if "error" not in data:
            st.success("Analysis Complete!")
            
            col1, col2 = st.columns([1, 1])
            
            with col1:
                st.image(image, caption="Uploaded Invoice", width="stretch")
            
            with col2:
                st.subheader("Edit Details")
                
                # Main Fields Form
                with st.container(border=True):
                    vendor = st.text_input("Vendor", value=data.get("vendor_name") or "")
                    date_val = st.text_input("Date", value=data.get("date") or "")
                    amount = st.number_input("Total Amount", value=float(data.get("total_amount") or 0.0), step=0.01)
                    currency = st.text_input("Currency", value=data.get("currency") or "USD")
                    category = st.selectbox(
                        "Category", 
                        ["Food", "Travel", "Office Supplies", "Technology", "Utilities", "Other"],
                        index=["Food", "Travel", "Office Supplies", "Technology", "Utilities", "Other"].index(data.get("category")) if data.get("category") in ["Food", "Travel", "Office Supplies", "Technology", "Utilities", "Other"] else 5
                    )

                st.subheader("Line Items")
                # Items as Editable Table
                items_data = data.get("items", [])
                if items_data:
                    items_df = pd.DataFrame(items_data)
                else:
                    items_df = pd.DataFrame(columns=["description", "qty", "price"])
                
                edited_items = st.data_editor(items_df, num_rows="dynamic", use_container_width=True)
                
                # Reconstruct Data Object for Saving
                final_data = {
                    "vendor_name": vendor,
                    "date": date_val,
                    "total_amount": amount,
                    "currency": currency,
                    "category": category,
                    "items": edited_items.to_dict("records")
                }
                
                if st.button("💾 Save to Database"):
                    success, message = agent.save_to_csv(final_data)
                    if success:
                        st.success("Saved to expenses.csv!")
                        import time
                        time.sleep(1) 
                        st.rerun()
                    else:
                        st.error(f"Failed to save to CSV: {message}")
        else:
             st.error(f"Extraction Failed: {data.get('error')}")

st.divider()

# Dashboard Section
st.markdown("---")
st.subheader("📊 Financial Overview")

# Load data
try:
    if os.path.exists("expenses.csv"):
        df = pd.read_csv("expenses.csv")
        
        # Metrics
        total_spent = df['total_amount'].sum()
        avg_spent = df['total_amount'].mean()
        
        m1, m2, m3 = st.columns(3)
        m1.metric("Total Spending", f"${total_spent:,.2f}")
        m2.metric("Average per Invoice", f"${avg_spent:,.2f}")
        m3.metric("Total Invoices", len(df))
        
        # Charts
        c1, c2 = st.columns(2)
        
        with c1:
            st.markdown("### 🍩 Spending by Category")
            category_group = df.groupby('category')['total_amount'].sum()
            st.bar_chart(category_group, color="#1E3A8A")
            
        with c2:
            st.markdown("### 🕒 Recent Transactions")
            st.dataframe(
                df[['date', 'vendor_name', 'total_amount', 'category']].tail(5),
                use_container_width=True,
                hide_index=True
            )
            
    else:
        st.info("No data yet. Process your first invoice to see analytics!")
except Exception as e:
    st.error(f"Error loading dashboard: {e}")
