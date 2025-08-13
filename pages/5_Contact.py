import streamlit as st
from streamlit_folium import st_folium
import folium

# --- Page Setup ---
st.set_page_config(page_title="Contact", 
page_icon="assets/LOGOBHARAT.png",
layout="wide")
# Single logo image
LOGO_IMAGE = "assets/LOGOBHARAT.png"
LOGO_NAME = "BHARAT HELIX"

# Set logo for main body and sidebar
st.logo(LOGO_IMAGE, icon_image=LOGO_IMAGE)

# --- Contact Section ---
#st.title("📬 Visit us at IIT Delhi")
#st.markdown("### Visit us at IIT Delhi")

# --- Columns: Contact Info | Map ---
col_contact, col_map = st.columns([1, 2], gap="large")

with col_contact:
    st.subheader("📨 Reach Out")

    st.markdown("""
    <div style='font-size: 16px; line-height: 2;'>
        <b>📧 Email:</b> <a href='bharathelix@gmail.com'>bharathelix@gmail.com</a><br>
        <b>🌐 Phone: +91 8921708318</b><br>
        <b>📍 Address:</b><br>
        3rd Floor, FITT, R&I Park<br>
        Indian Institute of Technology Delhi (IIT Delhi)<br>
        Hauz Khas, New Delhi - 110016, India
    </div>
    """, unsafe_allow_html=True)


    st.image("assets/FITTP.png", caption="FITT R&I PARK IIT DELHI", use_container_width=True)


with col_map:
    st.subheader("📬 Visit us at IIT Delhi")
    # Create Folium map
    m = folium.Map(location=[28.5450, 77.1926], zoom_start=16)  # Close to IIT Delhi
    folium.Marker(
        location=[28.5450, 77.1926],
        popup="FITT, IIT Delhi",
        icon=folium.Icon(color="red", icon="map-marker")
    ).add_to(m)

    # Render map
    st_folium(m, width=700, height=500)

# --- Footer Divider ---
st.markdown("---")
