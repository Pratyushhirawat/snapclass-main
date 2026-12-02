import streamlit as st

TEXT_DARK = "#1F2937"

def style_background_home():

    st.markdown("""
        <style>
                .stApp {
                   background: #0F1B4C !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }

                /* Text inside the light cards must be dark (I am Student / I am Teacher) */
                .stApp div[data-testid="stColumn"] h1,
                .stApp div[data-testid="stColumn"] h2,
                .stApp div[data-testid="stColumn"] h3,
                .stApp div[data-testid="stColumn"] h4,
                .stApp div[data-testid="stColumn"] p {
                    color: #1F2937 !important;
                }

         </style>
                   """
                ,unsafe_allow_html=True)
    
def style_background_dashboard():

    st.markdown("""
        <style>
                .stApp {
                   background: #E0E3FF !important;
                }

                /* Force dark text on the light dashboard background,
                   no matter which Streamlit theme (light/dark) is active */
                .stApp h1,
                .stApp h2,
                .stApp h3,
                .stApp h4,
                .stApp h5,
                .stApp h6,
                .stApp label,
                .stApp p,
                .stApp li,
                .stApp [data-testid="stWidgetLabel"] p,
                .stApp [data-testid="stMarkdownContainer"] p {
                    color: #1F2937 !important;
                }

                /* Inputs / dropdowns: light background, dark text */
                .stApp div[data-baseweb="select"] > div,
                .stApp div[data-baseweb="input"],
                .stApp div[data-baseweb="base-input"],
                .stApp div[data-baseweb="input"] > div,
                .stApp input,
                .stApp textarea {
                    background-color: #FFFFFF !important;
                    color: #1F2937 !important;
                }

                /* Outer box of text / password inputs: soft border instead of the dark one */
                .stApp div[data-baseweb="input"] {
                    border: 1px solid #C7CBF5 !important;
                    border-radius: 1rem !important;
                    overflow: hidden !important;
                }

                /* Placeholder text (username / Enter password) must be readable */
                .stApp input::placeholder,
                .stApp textarea::placeholder {
                    color: #9CA3AF !important;
                    -webkit-text-fill-color: #9CA3AF !important;
                    opacity: 1 !important;
                }

                /* Info / warning / error / success boxes: light box + dark text
                   (fixes the navy box where the text was invisible) */
                .stApp div[data-testid="stAlert"],
                .stApp div[data-testid="stAlertContainer"] {
                    background-color: #FFFFFF !important;
                    border: 1px solid #C7CBF5 !important;
                    border-radius: 1rem !important;
                }
                .stApp div[data-testid="stAlert"] *,
                .stApp div[data-testid="stAlertContainer"] * {
                    color: #1F2937 !important;
                }

                /* Voice recorder and camera boxes: light instead of dark */
                .stApp div[data-testid="stAudioInput"] > div,
                .stApp div[data-testid="stCameraInput"] > div {
                    background-color: #FFFFFF !important;
                    border: 1px solid #C7CBF5 !important;
                    border-radius: 1rem !important;
                    color: #1F2937 !important;
                }

                /* Tabs (Login / Register): readable text, blue underline instead of red/pink */
                .stApp [data-baseweb="tab-list"] button,
                .stApp [data-baseweb="tab"] {
                    background-color: transparent !important;
                    border: none !important;
                    outline: none !important;
                    box-shadow: none !important;
                    padding: 8px 16px !important;
                }
                .stApp [data-baseweb="tab-list"] button[data-baseweb="tab"] p,
                .stApp [data-baseweb="tab-list"] button[data-baseweb="tab"] span,
                .stApp [data-baseweb="tab-list"] [data-baseweb="tab"] p {
                    color: #1F2937 !important;
                    font-weight: 600 !important;
                }
                .stApp [data-baseweb="tab-highlight"] {
                    background-color: #5865F2 !important;
                }

         </style>
                   """
                ,unsafe_allow_html=True)
    

def style_base_layout():

    st.markdown("""
         <style>          
         @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
         @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');
               /* Hide Top Bar of streamlit */
                
                #MainMenu, footer, header {
                  visibility: hidden;
                }

                .block-container {
                padding-top: 1.5rem !important
                
                }
                h1 {
                     font-family: Climate Crisis, sans-serif !important;
                     font-size: 3.5rem !important;
                     line-height: 1.1 !important;
                     margin-bottom: 0rem !important;
                }

                h2 {
                     font-family: Climate Crisis, sans-serif !important;
                     font-size: 2rem !important;
                     line-height: 0.9 !important;
                     margin-bottom: 0rem !important;
                }
               h3, h4, p {
                     font-family: Outfit, sans-serif;  
                }


               button{
                  border-radius: 1.5rem !important;
                  background-color: #5865F2 !important;
                  color: white !important;
                  padding: 10px 20px !important;
                  border: none !important;
                  transition: transform 0.25s ease-in-out !important;
                }

               button[kind="secondary"] {
                  border-radius: 1.5rem !important;
                  background-color: #EB459E !important;
                  color: white !important;
                  padding: 10px 20px !important;
                  border: none !important;
                  transition: transform 0.25s ease-in-out !important;
                }

               button[kind="tertiary"] {
                  border-radius: 1.5rem !important;
                  background-color: black !important;
                  color: white !important;
                  padding: 10px 20px !important;
                  border: none !important;
                  transition: transform 0.25s ease-in-out !important;
                }

               button:hover{
                  transform: scale(1.05)}

               /* Button labels stay white (must come after the dark-text rules) */
               .stApp button p,
               .stApp button span,
               .stApp button [data-testid="stMarkdownContainer"] p {
                  color: white !important;
               }

         </style>
                   """
                ,unsafe_allow_html=True)
