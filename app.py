from PIL import Image
import requests
import streamlit as st
from streamlit_lottie import st_lottie

# Configurazione del titolo della pagina, dell'icona nella scheda e del layout
st.set_page_config(page_title="My Webpage", page_icon=":tada:", layout="wide")

def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

# Use local CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Uso di un file css separato
local_css("style/style.css")

# --- LOAD ASSETS ---
lottie_coding = load_lottieurl("https://assets9.lottiefiles.com/packages/lf20_w51pcehl.json")
# Caricamento delle immagini dei progetti dal repository locale usando percorsi relativi
img_vba_automation = Image.open("images/vba-automation.png").resize((800, 500))
img_sales_dashboard = Image.open("images/sales-dashboard.png").resize((800, 500))

# --- HEADER SECTION ---
with st.container():
    st.subheader("Hi, I am Samuele Rosica :wave:")
    st.title("A Passionate Data Analyst & Developer From Italy")
    st.write("I am passionate about finding ways to use Python and VBA to be more efficient and effective in business settings.")
    st.write("[Learn More >](https://github.com/tirocinante-ops)")

# --- WHAT I DO ---
with st.container():
    st.write("---")
    # Suddivisione della sezione in due colonne: descrizione testuale a sinistra e animazione Lottie a destra
    left_column, right_column = st.columns(2)
    with left_column:
        st.header("What I do")
        st.write("##")
        st.write(
            """
            Lorem Ipsum is simply dummy text of the printing and typesetting industry. Lorem Ipsum has been the industry's standard dummy text ever since 1966, when designers at Letraset and James Mosley, the librarian at St Bride Printing Library in London, took a 1914 Cicero translation and scrambled it to make dummy text for Letraset's Body Type sheets. It has survived not only many decades, but also the leap into electronic typesetting, remaining essentially unchanged. It was popularised thanks to these sheets and more recently with desktop publishing software like Aldus PageMaker and Microsoft Word including versions of Lorem Ipsum.
            """
        )
        st.write("[YouTube Channel >](https://youtube.com/c/CodingIsFun)")
    with right_column:
        st_lottie(lottie_coding, height=300, key="coding")

# --- SKILLS SECTION ---
with st.container():
    st.write("---")
    st.header("My Skills & Expertise")
    st.write("##")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("Python & Data Analysis")
        st.write("- Pandas, NumPy, Streamlit")
        st.write("- Data Cleaning & EDA")
        st.write("- Automated Reporting")
    with col2:
        st.subheader("Automation & VBA")
        st.write("- Excel VBA Macros")
        st.write("- Workflow Automation")
        st.write("- Data Transformation")
    with col3:
        st.subheader("Tools & Version Control")
        st.write("- Git & GitHub")
        st.write("- VS Code")
        st.write("- SQL & Databases")

# --- PROJECTS ---
with st.container():
    st.write("---")
    st.header("My Projects")
    st.write("##")
    image_column, text_column = st.columns((1, 2))
    with image_column:
        st.image(img_sales_dashboard)
    with text_column:
        st.subheader("Automated Sales Dashboard in Python")
        st.write(
            """
            Developed an interactive dashboard using Streamlit and Pandas to track monthly sales performance, 
            automating data ingestion and report generation for business stakeholders.
            """
        )
        st.markdown("[View on GitHub >](https://github.com/tirocinante-ops)")

with st.container():
    image_column, text_column = st.columns((1, 2))
    with image_column:
        st.image(img_vba_automation)
    with text_column:
        st.subheader("VBA Data Processing Automation Tool")
        st.write(
            """
            Created custom Excel VBA macros to clean, transform, and merge large datasets automatically, 
            reducing manual reporting time by over 50% in business operations.
            """
        )
        st.markdown("[View on GitHub >](https://github.com/tirocinante-ops)")

# --- CONTACT ---
with st.container():
    st.write("---")
    st.header("Get In Touch With Me!")
    st.write("##")

    # Verifica e integrazione del form di contatto
    contact_form = """
    <form action="https://formsubmit.co/de8dd4fba089bfca4c28799618a12be8" method="POST">
        <input type="hidden" name="_captcha" value="false">
        <input type="text" name="name" placeholder="Your name" required>
        <input type="email" name="email" placeholder="Your email" required>
        <textarea name="message" placeholder="Your message here" required></textarea>
        <button type="submit">Send</button>
    </form>
    """
    left_column, right_column = st.columns(2)
    with left_column:
        st.markdown(contact_form, unsafe_allow_html=True)
    with right_column:
        st.empty()