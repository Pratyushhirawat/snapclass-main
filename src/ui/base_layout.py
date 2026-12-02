import streamlit as st

def style_background_home():

    st.markdown("""
        <style>
                .stApp {
                   background: #5865F2 !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }

                /* Headings inside the home cards: black */
                .stApp div[data-testid="stColumn"] h1,
                .stApp div[data-testid="stColumn"] h2,
                .stApp div[data-testid="stColumn"] h3,
                .stApp div[data-testid="stColumn"] h4 {
                    color: #000000 !important;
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

                /* Headings and field labels: black */
                .stApp h1,
                .stApp h2,
                .stApp h3,
                .stApp h4,
                .stApp h5,
                .stApp h6,
                .stApp label,
                .stApp [data-testid="stWidgetLabel"] p {
                    color: #000000 !important;
                }

                /* Pop-up dialogs keep their own (dark) background, so keep their text white */
                div[role="dialog"] h1,
                div[role="dialog"] h2,
                div[role="dialog"] h3,
                div[role="dialog"] h4,
                div[role="dialog"] label,
                div[role="dialog"] [data-testid="stWidgetLabel"] p {
                    color: #FFFFFF !important;
                }

                /* Input boxes (username, password, name...): white box, visible text */
                .stApp div[data-baseweb="input"],
                .stApp div[data-baseweb="base-input"],
                .stApp div[data-baseweb="input"] > div,
                .stApp input,
                .stApp textarea {
                    background-color: #FFFFFF !important;
                    color: #000000 !important;
                    -webkit-text-fill-color: #000000 !important;
                }
                .stApp div[data-baseweb="input"],
                .stApp div[data-baseweb="base-input"],
                .stApp div[data-baseweb="input"] > div,
                .stApp div[data-baseweb="input"]:focus-within,
                .stApp div[data-baseweb="base-input"]:focus-within,
                .stApp input,
                .stApp textarea {
                    border: none !important;
                    box-shadow: none !important;
                    outline: none !important;
                }
                /* Newer Streamlit versions draw the black frame on these root elements */
                .stApp [data-testid="stTextInputRootElement"],
                .stApp [data-testid="stTextAreaRootElement"],
                .stApp [data-testid="stNumberInputContainer"],
                .stApp [data-testid="stTextInput"] [data-baseweb],
                .stApp [data-testid="stTextArea"] [data-baseweb],
                .stApp [data-testid="stNumberInput"] [data-baseweb] {
                    background-color: #FFFFFF !important;
                    border: 1px solid #C7CBF5 !important;
                    border-radius: 1rem !important;
                    box-shadow: none !important;
                    outline: none !important;
                }
                .stApp [data-testid="stTextInputRootElement"] > div,
                .stApp [data-testid="stTextInputRootElement"] [data-baseweb] > div,
                .stApp [data-testid="stTextInputRootElement"] input,
                .stApp [data-testid="stTextAreaRootElement"] > div,
                .stApp [data-testid="stTextAreaRootElement"] textarea {
                    background-color: #FFFFFF !important;
                    border: none !important;
                    box-shadow: none !important;
                    outline: none !important;
                }
                .stApp input::placeholder,
                .stApp textarea::placeholder {
                    color: #6B7280 !important;
                    -webkit-text-fill-color: #6B7280 !important;
                    opacity: 1 !important;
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

         </style>
                   """
                ,unsafe_allow_html=True)
