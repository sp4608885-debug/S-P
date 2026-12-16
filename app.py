import streamlit as st
import pandas as pd
import google.generativeai as genai

st.set_page_config(
    page_title="Mera Global Trade AI",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    .stApp { background-color: #0E1117; color: #E6EDF3; }
    h1, h2, h3 { color: #58D68D !important; }
    .metric-card {
        background: #161B22; border: 1px solid #30363D; border-radius: 12px;
        padding: 14px; margin-bottom: 10px; text-align: center;
    }
    .warn-box {
        background: #3D2B00; border-left: 4px solid #F0B429;
        padding: 10px 14px; border-radius: 8px; margin: 10px 0;
    }
    .stButton > button {
        width: 100%; background: #238636; color: white;
        border: none; border-radius: 8px; padding: 0.6rem; font-weight: 600;
    }
    @media (max-width: 768px) {
        h1 { font-size: 1.6rem !important; }
        h2 { font-size: 1.3rem !important; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

T = {
    "English": {
        "title": "🌐 Mera Global Trade AI",
        "subtitle": "AI-powered trade intelligence for India-linked trade",
        "api_key": "Gemini API Key",
        "api_help": "Session only. Not saved to disk.",
        "language": "Language",
        "tab1": "🧠 Trade Analyzer",
        "tab2": "🏭 Suppliers & Buyers",
        "tab3": "💰 Profit Calculator",
        "tab4": "⚖️ Compliance",
        "tab5": "✉️ Docs & Negotiation",
        "product": "Product name",
        "route": "Trade route (e.g. Steel pipes from China to Dubai)",
        "analyze": "Analyze Trade",
        "no_key": "Please enter your Gemini API key in the sidebar.",
        "warn_verify": "⚠️ AI output is guidance, not legal or tax advice. Verify HS codes and rules with a customs broker, CA, or official portals before acting.",
        "supplier_input": "Product / industry",
        "supplier_btn": "Find Suppliers & Buyers",
        "checklist_title": "Company Verification Checklist",
        "calc_title": "Real Net Profit Calculator",
        "qty": "Quantity (units)",
        "buy": "Buy price per unit",
        "sell": "Sell price per unit",
        "ship": "International shipping (total)",
        "ins": "Marine insurance (total)",
        "duty": "Customs duty (total)",
        "bank": "Bank / LC charges (total)",
        "qc": "QC inspection (total)",
        "docs": "Documentation cost (total)",
        "total_inv": "Total Investment",
        "total_sales": "Total Sales Value",
        "net_profit": "Net Profit / Loss",
        "margin": "Net Profit Margin %",
        "breakeven": "Break-even Price per unit",
        "comp_type": "Trade type",
        "comp_btn": "Check Compliance",
        "docs_type": "Document type",
        "docs_details": "Key details (product, prices, parties, terms)",
        "docs_btn": "Generate Draft",
        "send_warning": "🛑 IMPORTANT: Nothing here is sent automatically. You must review, edit, and personally send every message or document. Get your explicit permission before any outbound communication.",
    },
}
T["Hinglish"] = {
    "title": "🌐 Mera Global Trade AI",
    "subtitle": "India se jude trade ke liye AI-powered trade intelligence",
    "api_key": "Gemini API Key",
    "api_help": "Aapki key sirf is session mein rehti hai. Disk par kabhi save nahi hoti.",
    "language": "Bhasha (Language)",
    "tab1": "🧠 Trade Analyzer",
    "tab2": "🏭 Supplier & Buyer",
    "tab3": "💰 Profit Calculator",
    "tab4": "⚖️ Compliance",
    "tab5": "✉️ Docs & Negotiation",
    "product": "Product ka naam",
    "route": "Trade route (jaise Steel pipes China se Dubai)",
    "analyze": "Trade Analyze Karein",
    "no_key": "Kripya sidebar mein apni Gemini API key daalein.",
    "warn_verify": "⚠️ AI ka output sirf guidance hai, kanooni ya tax salah nahi. HS code aur rules ko customs broker, CA, ya official portal se verify karein.",
    "supplier_input": "Product / industry",
    "supplier_btn": "Supplier & Buyer Dhundhein",
    "checklist_title": "Company Verification Checklist",
    "calc_title": "Real Net Profit Calculator",
    "qty": "Quantity (units)",
    "buy": "Buy price per unit",
    "sell": "Sell price per unit",
    "ship": "International shipping (total)",
    "ins": "Marine insurance (total)",
    "duty": "Customs duty (total)",
    "bank": "Bank / LC charges (total)",
    "qc": "QC inspection (total)",
    "docs": "Documentation cost (total)",
    "total_inv": "Total Investment",
    "total_sales": "Total Sales Value",
    "net_profit": "Net Profit / Loss",
    "margin": "Net Profit Margin %",
    "breakeven": "Break-even Price per unit",
    "comp_type": "Trade type",
    "comp_btn": "Compliance Check Karein",
    "docs_type": "Document type",
    "docs_details": "Key details (product, prices, parties, terms)",
    "docs_btn": "Draft Banayein",
    "send_warning": "🛑 ZAROORI: Yahan kuch bhi automatically send nahi hota. Har message ya document ko aap khud review karke bhejein. Bahar koi bhi communication karne se pehle apni permission zaroor lein.",
}

T["Hindi"] = {
    "title": "🌐 मेरा ग्लोबल ट्रेड AI",
    "subtitle": "भारत से जुड़े व्यापार के लिए AI-संचालित ट्रेड इंटेलिजेंस",
    "api_key": "Gemini API Key",
    "api_help": "आपकी key केवल इस सेशन में रहती है। इसे डिस्क पर कभी सेव नहीं किया जाता।",
    "language": "भाषा",
    "tab1": "🧠 ट्रेड एनालाइज़र",
    "tab2": "🏭 सप्लायर और खरीदार",
    "tab3": "💰 प्रॉफ़िट कैलकुलेटर",
    "tab4": "⚖️ अनुपालन",
    "tab5": "✉️ डॉक्स और बातचीत",
    "product": "उत्पाद का नाम",
    "route": "ट्रेड रूट (जैसे चीन से दुबई स्टील पाइप)",
    "analyze": "ट्रेड का विश्लेषण करें",
    "no_key": "कृपया साइडबार में अपनी Gemini API key दर्ज करें।",
    "warn_verify": "⚠️ AI का आउटपुट केवल मार्गदर्शन है, कानूनी या कर सलाह नहीं। HS कोड और नियमों की पुष्टि कस्टम्स ब्रोकर, CA या आधिकारिक पोर्टल से करें।",
    "supplier_input": "उत्पाद / उद्योग",
    "supplier_btn": "सप्लायर और खरीदार खोजें",
    "checklist_title": "कंपनी सत्यापन चेकलिस्ट",
    "calc_title": "वास्तविक शुद्ध लाभ कैलकुलेटर",
    "qty": "मात्रा (यूनिट)",
    "buy": "खरीद मूल्य प्रति यूनिट",
    "sell": "विक्रय मूल्य प्रति यूनिट",
    "ship": "अंतरराष्ट्रीय शिपिंग (कुल)",
    "ins": "मरीन इंश्योरेंस (कुल)",
    "duty": "कस्टम्स ड्यूटी (कुल)",
    "bank": "बैंक / LC शुल्क (कुल)",
    "qc": "QC निरीक्षण (कुल)",
    "docs": "दस्तावेज़ लागत (कुल)",
    "total_inv": "कुल निवेश",
    "total_sales": "कुल बिक्री मूल्य",
    "net_profit": "शुद्ध लाभ / हानि",
    "margin": "शुद्ध लाभ मार्जिन %",
    "breakeven": "ब्रेक-ईवन मूल्य प्रति यूनिट",
    "comp_type": "ट्रेड का प्रकार",
    "comp_btn": "अनुपालन जांचें",
    "docs_type": "दस्तावेज़ का प्रकार",
    "docs_details": "मुख्य विवरण (उत्पाद, कीमतें, पक्ष, शर्तें)",
    "docs_btn": "ड्राफ़्ट बनाएं",
    "send_warning": "🛑 महत्वपूर्ण: यहाँ कुछ भी अपने-आप नहीं भेजा जाता। हर संदेश या दस्तावेज़ को आप स्वयं जांचकर भेजें। बाहर कोई भी संवाद करने से पहले अपनी स्पष्ट अनुमति लें।",
} 
# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.header("⚙️ Settings")
    api_key = st.text_input(
        "Gemini API Key",
        type="password",
        help="Session only. Not saved to disk.",
        key="api_key",
    )
    lang = st.selectbox(
        "Language / भाषा / Bhasha",
        ["English", "Hinglish", "Hindi"],
        key="lang",
    )

L = T[lang]
st.title(L["title"])
st.caption(L["subtitle"])

# ---------------- GEMINI HELPER ----------------
LANG_INSTRUCTION = {
    "English": "Respond in clear English.",
    "Hinglish": "Respond in Hinglish (Hindi written in Roman script, mixed with English trade terms).",
    "Hindi": "Respond in Hindi (Devanagari script). Keep standard trade terms like HS Code, IEC, LC in English in brackets.",
}


def ask_gemini(prompt):
    if not api_key:
        return L["no_key"]
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        full_prompt = LANG_INSTRUCTION[lang] + "\n\n" + prompt
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return "❌ Error: " + str(e)


def show_ai(text):
    st.markdown(text)
    st.markdown('<div class="warn-box">' + L["warn_verify"] + "</div>", unsafe_allow_html=True)
  
# ---------------- TABS ----------------
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [L["tab1"], L["tab2"], L["tab3"], L["tab4"], L["tab5"]]
)

# ---------------- TAB 1: TRADE ANALYZER ----------------
with tab1:
    product = st.text_input(L["product"], key="t1_product")
    route = st.text_input(L["route"], key="t1_route")

    if st.button(L["analyze"], key="t1_btn"):
        if not product or not route:
            st.warning("Product aur route dono bharein / Please fill both fields.")
        else:
            with st.spinner("Analyzing..."):
                prompt = f"""
You are an expert India-focused international trade consultant.
Product: {product}
Trade route: {route}

Produce a structured report with these sections. For market demand, label each
point as [VERIFIED FACT] (with source type) or [ESTIMATE] (with reasoning).
If you are not certain of a figure, say so. Do not invent statistics.

1. Exact HS Code: 6-digit HS code plus the national extension (India ITC-HS 8-digit, UAE 8-digit). Explain how it was determined and recommend confirming on the official tariff database.
2. Origin and Destination Market Demand: separate verified facts from estimates.
3. Best Trade Route and Ports: origin port, destination port, transit options, typical transit time, major shipping lines.
4. Legal and RBI Merchanting Trade Transaction (MTT) Compliance if operated from India: IEC requirement, AD Bank requirements, RBI MTT rules (net-off of proceeds, timelines, documentation), product restrictions.
5. Risk Analysis: payment, FX, quality, sanctions and restricted-party screening, logistics, regulatory change. Give Low, Medium or High for each.
Keep it practical and concise.
"""
                result = ask_gemini(prompt)
            show_ai(result)

# ---------------- TAB 2: SUPPLIER & BUYER FINDER ----------------
with tab2:
    s_input = st.text_input(L["supplier_input"], key="t2_input")

    if st.button(L["supplier_btn"], key="t2_btn"):
        if not s_input:
            st.warning("Product/industry likhein / Please enter a product or industry.")
        else:
            with st.spinner("Searching..."):
                prompt = f"""
Product / industry: {s_input}

Provide:
1. Manufacturing Hubs: key regions for this product in China, India and other major producers, and why each is known for it.
2. Average MOQ: typical minimum order ranges, marked [ESTIMATE], noting it varies by supplier.
3. Target Buyer Industries: which industries buy it and in which markets (UAE, GCC, Africa). Mark demand claims as [ESTIMATE] unless well known.
4. Step-by-step Company Verification Checklist to avoid fraud:
   - MCA India: search CIN or LLPIN on mca.gov.in, check status, directors, charges
   - UAE: verify trade licence and company number via the emirate's economic department or National Economic Register (NER)
   - China: verify on the National Enterprise Credit Information Publicity System
   - Domain check: WHOIS age, consistent business email, no free-mail for business
   - Video call with the factory, live tour, verify business licence
   - Never pay 100% advance; use LC or escrow-style terms; check references
   - Red flags list
Keep it actionable.
"""
                result = ask_gemini(prompt)
            st.subheader(L["checklist_title"])
            show_ai(result)
          
# ---------------- TAB 3: PROFIT CALCULATOR ----------------
with tab3:
    st.subheader(L["calc_title"])
    c1, c2 = st.columns(2)
    with c1:
        qty = st.number_input(L["qty"], min_value=0.0, value=1000.0, step=1.0)
        buy = st.number_input(L["buy"], min_value=0.0, value=10.0, step=0.01)
        sell = st.number_input(L["sell"], min_value=0.0, value=14.0, step=0.01)
        ship = st.number_input(L["ship"], min_value=0.0, value=500.0, step=1.0)
        ins = st.number_input(L["ins"], min_value=0.0, value=100.0, step=1.0)
    with c2:
        duty = st.number_input(L["duty"], min_value=0.0, value=0.0, step=1.0)
        bank = st.number_input(L["bank"], min_value=0.0, value=150.0, step=1.0)
        qc = st.number_input(L["qc"], min_value=0.0, value=100.0, step=1.0)
        docs = st.number_input(L["docs"], min_value=0.0, value=50.0, step=1.0)

    goods_cost = qty * buy
    other_costs = ship + ins + duty + bank + qc + docs
    total_investment = goods_cost + other_costs
    total_sales = qty * sell
    net_profit = total_sales - total_investment
    margin = (net_profit / total_sales * 100) if total_sales else 0.0
    breakeven = (total_investment / qty) if qty else 0.0

    m1, m2 = st.columns(2)
    m1.markdown('<div class="metric-card"><small>' + L["total_inv"] + '</small><h3>' + f"{total_investment:,.2f}" + '</h3></div>', unsafe_allow_html=True)
    m2.markdown('<div class="metric-card"><small>' + L["total_sales"] + '</small><h3>' + f"{total_sales:,.2f}" + '</h3></div>', unsafe_allow_html=True)
    m3, m4 = st.columns(2)
    color = "#2EA043" if net_profit >= 0 else "#F85149"
    m3.markdown('<div class="metric-card"><small>' + L["net_profit"] + '</small><h3 style="color:' + color + '">' + f"{net_profit:,.2f}" + '</h3></div>', unsafe_allow_html=True)
    m4.markdown('<div class="metric-card"><small>' + L["margin"] + '</small><h3>' + f"{margin:.2f}" + '%</h3></div>', unsafe_allow_html=True)
    st.markdown('<div class="metric-card"><small>' + L["breakeven"] + '</small><h3>' + f"{breakeven:,.4f}" + '</h3></div>', unsafe_allow_html=True)

    breakdown = pd.DataFrame(
        {
            "Item": [L["buy"], L["ship"], L["ins"], L["duty"], L["bank"], L["qc"], L["docs"]],
            "Amount": [goods_cost, ship, ins, duty, bank, qc, docs],
        }
    )
    st.dataframe(breakdown, use_container_width=True, hide_index=True)

# ---------------- TAB 4: COMPLIANCE ----------------
with tab4:
    trade_type = st.selectbox(
        L["comp_type"],
        ["Merchanting Trade (MTT)", "Export from India", "Import to India"],
        key="t4_type",
    )
    comp_product = st.text_input(L["product"], key="t4_product")

    if st.button(L["comp_btn"], key="t4_btn"):
        with st.spinner("Checking..."):
            prompt = f"""
Trade type: {trade_type}
Product: {comp_product or "not specified"}

Check and list the applicable rules for:
- RBI (including MTT directions where relevant)
- FEMA (export/import realisation, payment and repatriation timelines)
- IEC (Import Export Code) requirements
- GST (applicability, LUT or bond for exports, IGST treatment)
- Customs (documentation, valuation, restricted or prohibited status, ICEGATE filing)

For each: state the requirement, the consequence of non-compliance, and the document or proof needed. Mark anything uncertain as "Verify with CA / customs broker". Note that rules change; advise checking the latest RBI, CBIC and DGFT notifications.
"""
            result = ask_gemini(prompt)
        show_ai(result)
      
# ---------------- TAB 5: DOCS & NEGOTIATION ----------------
with tab5:
    st.markdown('<div class="warn-box">' + L["send_warning"] + "</div>", unsafe_allow_html=True)
    doc_type = st.selectbox(
        L["docs_type"],
        [
            "Supplier Price Negotiation Email",
            "Buyer Sales Proposal",
            "Proforma Invoice Structure",
            "QC Checklist",
        ],
        key="t5_type",
    )
    details = st.text_area(L["docs_details"], height=150, key="t5_details")

    if st.button(L["docs_btn"], key="t5_btn"):
        with st.spinner("Drafting..."):
            prompt = f"""
Document type: {doc_type}
Details: {details or "not provided, use placeholders in [square brackets]"}

Produce a professional, ready-to-edit draft. Use placeholders like [Supplier Name],
[Price], [Date] where information is missing. Keep the tone respectful and firm.
Do NOT present it as already sent. End with a short checklist of what the user should
verify or fill in before sending.
"""
            result = ask_gemini(prompt)
        st.markdown(result)
        st.markdown('<div class="warn-box">' + L["send_warning"] + "</div>", unsafe_allow_html=True)
