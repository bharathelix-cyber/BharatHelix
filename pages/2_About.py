import streamlit as st
from PIL import Image

st.set_page_config(page_title="Team",
page_icon="assets/LOGOBHARAT.png",
layout="wide")
# Single logo image
LOGO_IMAGE = "assets/LOGOBHARAT.png"
LOGO_NAME = "BHARAT HELIX"

# Set logo for main body and sidebar
st.logo(LOGO_IMAGE, icon_image=LOGO_IMAGE)

# --- Header with Profile and Bio ---
col1, col2, col3, col4, col5 = st.columns([2,2,.5,2,2])
with col1:
    image = Image.open("assets/ME.png")
    image.thumbnail((250, 250))
    st.image(image, caption="Hi, I'm Imran!")
with col2:
    st.markdown("""
        <h1 style='color: #1f77b4;'>Imran Husain</h1>
        <h3 style='margin-top:-10px; color: #666;'>Founder | CEO</h3>
        <h4 style='margin-top:-10px; font-size:15px; font-weight:500; color: #444;'>
            I’m a passionate engineer focused on product design and development. As the founder and CEO, I lead our vision to build scalable solutions that make the world healthier and better through innovation.
        </h4>
        <p style='margin-top:10px;'>
            <a href='https://www.linkedin.com/in/imranhusen/ ' target='_blank' style='text-decoration: none; margin-right: 15px;'>
                <img src='https://cdn-icons-png.flaticon.com/512/174/174857.png' width='24' style='vertical-align: middle;' /> LinkedIn
            </a>
            <a href='https://www.imranhusain.in' target='_blank' style='text-decoration: none;'>
                <img src='https://cdn-icons-png.flaticon.com/512/841/841364.png' width='24' style='vertical-align: middle;' /> Website
            </a>
        </p>
    """, unsafe_allow_html=True)


with col4:
    image = Image.open("assets/TISPY.png")
    image.thumbnail((500, 500))
    st.image(image, caption="Hi, I'm Hanna!")
with col5:
    st.markdown("""
        <h1 style='color: #1f77b4;'>Hanna Joseph</h1>
        <h3 style='margin-top:-10px; color: #666;'>Co-Founder | CTO</h3>
        <h4 style='margin-top:-10px; font-size:15px; font-weight:500; color: #444;'>
            I lead R&D and product development for systems that enable rapid and accurate infectious disease diagnostics. I am passionate about creating innovative, accessible solutions that bridge the gap between advanced molecular diagnostics and real-world healthcare needs.
        </h4>
        <p style='margin-top:10px;'>
            <a href='https://www.linkedin.com/in/hanna-joseph-40925814a/ ' target='_blank' style='text-decoration: none; margin-right: 15px;'>
                <img src='https://cdn-icons-png.flaticon.com/512/174/174857.png' width='24' style='vertical-align: middle;' /> LinkedIn
            </a>

        </p>
    """, unsafe_allow_html=True)


st.markdown("---")



# --- Header with Profile and Bio ---
col1, col2, col3, col4, col5 = st.columns([2,2,.5,2,2])
with col1:
    st.header("OUR PARTNERS")
with col2:
    st.markdown("""
        <h1 style='color: #1f77b4;'>Imtiazul Haq</h1>
        <h3 style='margin-top:-10px; color: #666;'>Co-Founder |Business Development </h3>
        <h4 style='margin-top:-10px; font-size:15px; font-weight:500; color: #444;'>
            I help scale our business through strategic partnerships and growth initiatives. My role focuses on expanding our reach and building lasting relationships that support our mission.
        </h4>
    """, unsafe_allow_html=True)

with col4:
    image = Image.open("assets/fitt.png")
    image.thumbnail((500, 500))
    st.image(image, caption="Hi, I'm Incubator!")
with col5:
    st.markdown("""
        <h1 style='color: #1f77b4;'>FITT IIT DELHI </h1>
        <h3 style='margin-top:-10px; color: #666;'>Incubator | Mentor</h3>
        <h4 style='margin-top:-10px; font-size:15px; font-weight:500; color: #444;'>
            We’re proudly incubated at FITT, IIT Delhi — a premier innovation hub that supports our journey with mentorship, resources, and a strong network in science and technology.
        </h4>
        <p style='margin-top:10px;'>
            <a href='https://www.linkedin.com/company/fittiitdelhi/' target='_blank' style='text-decoration: none; margin-right: 15px;'>
                <img src='https://cdn-icons-png.flaticon.com/512/174/174857.png' width='24' style='vertical-align: middle;' /> LinkedIn
            </a>
            <a href='https://fitt-iitd.in/web/home' target='_blank' style='text-decoration: none;'>
                <img src='https://cdn-icons-png.flaticon.com/512/841/841364.png' width='24' style='vertical-align: middle;' /> Website
            </a>
        </p>
    """, unsafe_allow_html=True)
st.markdown("--------------------------------------------------")

st.header("Associates with")
col1, col2, col3, col4, col5 = st.columns([2,2,.5,2,2])
with col1:
    image = Image.open("assets/SINE.png")
    image.thumbnail((200, 200))
    st.image(image, caption="IIT Bombay!")
with col2:
    st.markdown("""
        <h1 style='color: #1f77b4;'>SINE IIT Bombay </h1>
        <h3 style='margin-top:-10px; color: #666;'>NIDHI EIR 2024| Mentor</h3>
        <h4 style='margin-top:-10px; font-size:15px; font-weight:500; color: #444;'>
            The NIDHI-EIR Programme would provide subsistence grant to an aspiring or budding entrepreneur of considerable potential for pursuing a promising technology business idea.
        </h4>
        <p style='margin-top:10px;'>
            <a href='https://www.sineiitb.org/ 'target='_blank' style='text-decoration: none;'>
                <img src='https://cdn-icons-png.flaticon.com/512/841/841364.png' width='24' style='vertical-align: middle;' /> Website
            </a>
        </p>
    """, unsafe_allow_html=True)
