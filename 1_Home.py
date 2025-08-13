import streamlit as st
from PIL import Image
import pandas as pd
import matplotlib.pyplot as plt

import altair as alt
#st.title("🏠 Home – Bharat Helix")
#st.header("")
st.set_page_config(
    page_title="Bharat Helix",
    page_icon="assets/LOGOBHARAT.png",
    layout="wide"
)
# Single logo image
LOGO_IMAGE = "assets/LOGOBHARAT.png"
LOGO_NAME = "BHARAT HELIX"

# Set logo for main body and sidebar
st.logo(LOGO_IMAGE, icon_image=LOGO_IMAGE)
#st.sidebar.markdown(f"## {LOGO_NAME}")


# --- Header with Profile and Bio ---
col1, col2, col3 = st.columns([3,.3,2])
with col1:


    st.markdown("""
        <h1 style='font-size:60px;  color: #1f77b4;'>BHARAT HELIX</h1>
        <h3 style='margin-top:-10px; font-size:25px; color: #666;'>Real Time PCR | Infection Disease Diagnostics | Smart Health Care</h3>
        <h4 style='padding: 50px 0; margin-top:-10px; font-size:32px; font-weight:500; color: #444;'>
            A world where diagnosing infectious diseases like TB, HPV, or HIV is fast, affordable, and automated — without the need for labs or technicians.
        </h4>
    """, unsafe_allow_html=True)
with col3:
    image = Image.open("assets/M1.png")
    image.thumbnail((900, 900))
    st.image(image, caption=" GeneDX Machine")

st.markdown("---")


cole1, cole2, cole3 = st.columns([2,.5,2])
with cole1:
        st.image("assets/cart.png", caption="Cartridges", use_container_width=True)






with cole3:
    

        st.markdown("""
        
        <h1 style='font-size:50px; padding: 50px 0; color: #1f77b4;'>Featured Innovation</h1>

        """, unsafe_allow_html=True)


        st.markdown("""
        
        **Bharat Helix** is building an **IoT-based Real-Time PCR (RT-PCR)** diagnostic platform that:
        - 🧪 Delivers results in **under 2 hours**
        - ⚙️ Requires **no external equipment or manual steps**
        - 🌐 Works even in **rural or resource-limited areas**

        It's time to **redefine molecular diagnostics** in India and beyond.
        """)
    # --- Featured Innovation ---
        st.markdown("""
        ### Smart Health Screening  
        A portable **AI-powered RT-PCR tool** designed to:
        - Detect diseases **on-site**
        - Cut diagnostic time by **70%**
        - Enable **privacy-focused** screening in low-access areas
        """)

#st.markdown("---")



##st.markdown("---")
st.divider()

# Chart example



USD_TO_INR = 87
USD_B_to_INR_Cr = lambda x: x * 1000 * USD_TO_INR
USD_M_to_INR_Cr = lambda x: (x * USD_TO_INR) / 10

# =============================================================================
# 📊 Infectious Disease Burden – India vs Global
# =============================================================================
st.subheader("📊 Infectious Diseases: India vs Global")
colii1, colii2,colii3 = st.columns([2,1.75,1])
with colii1:
    other_disease_data = {
    "Disease": ["TB", "Cervical Cancer (HPV)", "STIs (non-HIV)"],
    "India Cases (M)": [2.1, 0.13, 94.4],
    "India Deaths (K)": [250, 35.7, 50],
    "Global Cases (M)": [10.8, 0.6, 374],
    "Global Deaths (M)": [1.25, 0.35, 2.5]
    }
    st.dataframe(pd.DataFrame(other_disease_data).set_index("Disease").style.format(precision=2))
with colii2:
    st.image("assets/TB.jpg", caption="Tuberculosis", use_container_width=True)

with colii3:
    st.image("assets/HPVV.jpg", caption="HPV", use_container_width=True)

st.divider()

# =============================================================================
# 📋 Global TAM Summary Table
# =============================================================================
st.subheader("📋 Table 1: Global TAM Summary (2023–2030) – USD Billion")

global_data = {
    "Market Segment": [
        "TB Diagnostics", "HPV Diagnostics (Molecular)", "STD Diagnostics (Molecular)",
        "Infectious Disease IVD (Respiratory)", "Malaria Diagnostics"
    ],
    "Global TAM Base (USD B)": [2.279, 0.664, 13.8, 21.4, 0.7591],
    "Global Forecast (2030, USD B)": [3.185, 1.161, 25.7, 31.5, 1.0],
    "Global CAGR (%)": [5.8, 9.5, 7.2, 8.0, 2.6],
    "Key Diseases": [
        "Tuberculosis (Latent & Active)", "HPV, Cervical Cancer",
        "HIV, HSV, Hepatitis, Chlamydia, Gonorrhea", "COVID-19, Flu, RSV, Adenovirus",
        "Plasmodium spp. (Malaria)"
    ],
    "Sources": [
        "WHO / GVR", "Grand View Research", "GMI Insights",
        "MarketsandMarkets", "GVR Malaria"
    ]
}
df_global = pd.DataFrame(global_data)
df_global.loc[len(df_global)] = ["TOTAL", df_global["Global TAM Base (USD B)"].sum(),
                                 df_global["Global Forecast (2030, USD B)"].sum(), None, None, None]

st.dataframe(df_global.style.format({
    "Global TAM Base (USD B)": "{:.2f}",
    "Global Forecast (2030, USD B)": "{:.2f}",
    "Global CAGR (%)": "{:.1f}"
}), use_container_width=True)

st.divider()

# =============================================================================
# 📋 India PCR Panel Market – INR & USD
# =============================================================================

panel_data = {
    "Panel Test Category": [
        "TB PCR Panel", "HPV & Cervical Panel", "STD Panel (Men & Women)",
        "Fever Panel (Multiplex)", "Respiratory Panel (PCR)"
    ],
    "India TAM Base (USD M)": [338.10, 110.30, 124.00, 65.00, 70.00],
    "India Forecast (2030, USD M)": [535.70, 284.00, 257.30, 300.00, 700.00],
    "India CAGR (%)": [6.8, 14.5, 9.2, 8.8, 10.0]
}

df_panel = pd.DataFrame(panel_data)
df_panel["India TAM Base (INR Cr)"] = df_panel["India TAM Base (USD M)"].apply(USD_M_to_INR_Cr)
df_panel["India Forecast (INR Cr)"] = df_panel["India Forecast (2030, USD M)"].apply(USD_M_to_INR_Cr)

df_usd = df_panel[["Panel Test Category", "India TAM Base (USD M)", "India Forecast (2030, USD M)"]]
df_inr = df_panel[["Panel Test Category", "India TAM Base (INR Cr)", "India Forecast (INR Cr)", "India CAGR (%)"]]

df_usd.loc[len(df_usd)] = [
    "TOTAL", df_usd["India TAM Base (USD M)"].sum(), df_usd["India Forecast (2030, USD M)"].sum()
]

df_inr.loc[len(df_inr)] = [
    "TOTAL", df_inr["India TAM Base (INR Cr)"].sum(), df_inr["India Forecast (INR Cr)"].sum(), None
]
########################################################
st.subheader("📊 Global TAM Base – USD Billion")
chart1 = alt.Chart(df_global[df_global["Market Segment"] != "TOTAL"]).mark_bar().encode(
    x=alt.X("Market Segment:N", title="Segment"),
    y=alt.Y("Global TAM Base (USD B):Q", title="USD Billion"),
    tooltip=["Market Segment", "Global TAM Base (USD B)", "Global Forecast (2030, USD B)", "Global CAGR (%)"]
    ).properties(width=600, height=400)
st.altair_chart(chart1, use_container_width=True)
#########################################
st.divider()

# === Combined Table 2: PCR Market – USD Million & INR Crore ===

# Add Diseases Info
diseases = [
    "Mycobacterium tuberculosis complex",
    "HPV genotyping, Pap smear, cervical cancer screening",
    "Chlamydia, Gonorrhea, HSV, Trichomonas, HIV, Hepatitis A–E, EBV, CMV",
    "Dengue, Malaria, Typhoid, Leptospira, Scrub Typhus, Chikungunya, Zika",
    "COVID-19, Influenza (H1N1, H3N2), RSV, Adenovirus"
]

# Create combined table
df_combined = df_panel[[
    "Panel Test Category",
    "India TAM Base (USD M)",
    "India Forecast (2030, USD M)",
    "India TAM Base (INR Cr)",
    "India Forecast (INR Cr)",
    "India CAGR (%)"
]].copy()

df_combined["Includes Diseases"] = diseases

# Reorder columns
df_combined = df_combined[[
    "Panel Test Category", "Includes Diseases",
    "India TAM Base (USD M)", "India Forecast (2030, USD M)",
    "India TAM Base (INR Cr)", "India Forecast (INR Cr)",
    "India CAGR (%)"
]]

# Add Total row
total_row = {
    "Panel Test Category": "TOTAL",
    "Includes Diseases": "",
    "India TAM Base (USD M)": df_combined["India TAM Base (USD M)"].sum(),
    "India Forecast (2030, USD M)": df_combined["India Forecast (2030, USD M)"].sum(),
    "India TAM Base (INR Cr)": df_combined["India TAM Base (INR Cr)"].sum(),
    "India Forecast (INR Cr)": df_combined["India Forecast (INR Cr)"].sum(),
    "India CAGR (%)": None
}
df_combined.loc[len(df_combined)] = total_row

# Display the table
st.markdown("#### 📋 Table 2: PCR Market – USD Million & INR Crore")
st.dataframe(df_combined.style.format({
    "India TAM Base (USD M)": "{:,.2f}",
    "India Forecast (2030, USD M)": "{:,.2f}",
    "India TAM Base (INR Cr)": "₹{:,.0f}",
    "India Forecast (INR Cr)": "₹{:,.0f}",
    "India CAGR (%)": "{:.1f}%"
}, na_rep="-"), use_container_width=True)


st.divider()

# =============================================================================
# 📊 Disease-Specific Market Visualizations
# =============================================================================

# --- Market Data per Disease
tb_data = pd.Series([0.269, 0.429], index=["2023", "2030"])
hpv_data = pd.Series([0.1103, 0.189], index=["2023", "2030"])
hiv_data = pd.Series([0.0763, 0.112], index=["2023", "2030"])
std_data = pd.Series([0.069, 0.11], index=["2023", "2030"])

def plot_custom_bar(series, title, color="#4E79A7"):
    fig, ax = plt.subplots(figsize=(4, 2.5))
    bars = ax.bar(series.index, series.values, color=color, width=0.4)
    ax.set_ylabel("USD Billion")
    ax.set_title(title, fontsize=10)
    for bar in bars:
        yval = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2.0, yval + 0.01, f"{yval:.2f}", ha='center', va='bottom', fontsize=8)
    ax.spines[['top', 'right']].set_visible(False)
    st.pyplot(fig)




global_tam_disease = pd.Series([14.75, 36.4, 9.3, 11.5], index=["TB", "HIV", "HPV", "STI/STD"])

# =============================================================================
# 🌐 Global Pie Chart + Notes
# =============================================================================
coli1, coli2 = st.columns([1, 2])
with coli1:
    st.subheader("🌐 Global TAM by Disease")
    fig2, ax2 = plt.subplots()
    ax2.pie(global_tam_disease, labels=global_tam_disease.index, autopct='%1.1f%%', startangle=90,
            colors=["#4E79A7", "#F28E2B", "#E15759", "#76B7B2"])
    ax2.axis('equal')
    st.pyplot(fig2)
    st.caption("Global Infectious Disease TAM (USD Billion)")

with coli2:
    st.markdown("""
### 🧾 Contextual Notes:
- **TB Diagnostics (India)**: Based on latent TB detection market—USD 323.8M in 2023, projected USD 557.5M by 2030 (CAGR ~8.1%) :contentReference[oaicite:2]{index=2}  
- **HPV Diagnostics (India)**: India HPV & Pap test market was USD 110.3M in 2023, forecast to reach USD 284.0M by 2030 (CAGR ~14.5%) :contentReference[oaicite:3]{index=3}  
- **STD Molecular Diagnostics (India)**: Estimated USD 107.2M in 2024, reaching USD 257.3M by 2033 (CAGR ~10.2%) :contentReference[oaicite:4]{index=4}  
- **Infectious Respiratory Disease Diagnostics (India)**: USD 1,658.8M in 2024 toward USD 2,507.8M by 2030 (CAGR ~7.3%) :contentReference[oaicite:5]{index=5}  

- **Global values**: compiled from leading market studies across 2023–24 base years, showing 2023/24 TAM and projected near‑term forecasts.
""")

    st.caption("Data sources: Grand View Research India country reports, Horizon/GVR global forecasts, WHO, Precedence Research, Fortunebusinessinsights.")
