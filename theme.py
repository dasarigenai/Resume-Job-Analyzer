import streamlit as st


def apply_theme():

    if "dark_mode" not in st.session_state:

        st.session_state.dark_mode = False


    # ==========================
    # REMOVE TOP EMPTY SPACE
    # ==========================

    st.markdown(
        """
        <style>

        .block-container {

            padding-top: 1rem !important;

            padding-bottom: 2rem !important;

        }


        header[data-testid="stHeader"] {

            height:0rem;

            background:transparent;

        }


        </style>
        """,
        unsafe_allow_html=True
    )


    # ==========================
    # SIDEBAR TOGGLE
    # ==========================

    st.sidebar.title("⚙️ Settings")


    st.session_state.dark_mode = st.sidebar.toggle(
        "🌙 Dark Mode",
        value=st.session_state.dark_mode
    )



    # ==========================
    # DARK MODE
    # ==========================

    if st.session_state.dark_mode:


        st.markdown(
            """
            <style>


            /* MAIN BACKGROUND */

            .stApp {

                background:#0F172A;

                color:#F8FAFC;

            }



            /* TEXT */

            h1,h2,h3,h4,h5,h6,p,label {

                color:#F8FAFC !important;

            }



            /* TOP AREA */

            header[data-testid="stHeader"] {

                background:#0F172A;

            }



            /* FILE UPLOADER */


            div[data-testid="stFileUploader"] {

                background:#1E293B;

                padding:15px;

                border-radius:15px;

            }


            div[data-testid="stFileUploader"] label {

                color:white !important;

            }



            /* TEXT AREA */


            textarea {

                background:#1E293B !important;

                color:white !important;

                border-radius:12px;

            }



            /* INPUT TEXT */


            input {

                background:#1E293B !important;

                color:white !important;

            }



            /* METRICS */


            div[data-testid="stMetric"] {

                background:#1E293B;

                padding:20px;

                border-radius:15px;

            }


            div[data-testid="stMetricLabel"] {

                color:#CBD5E1 !important;

            }


            div[data-testid="stMetricValue"] {

                color:#38BDF8 !important;

            }



            /* EXPANDER */


            div[data-testid="stExpander"] {

                background:#1E293B;

                border-radius:15px;

            }



            /* BUTTON */


            button {

                border-radius:12px !important;

            }



            button[kind="primary"] {

                background:#2563EB !important;

                color:white !important;

            }



            /* SIDEBAR */


            section[data-testid="stSidebar"] {

                background:#020617;

            }


            section[data-testid="stSidebar"] * {

                color:white !important;

            }



            </style>

            """,

            unsafe_allow_html=True

        )



    # ==========================
    # LIGHT MODE
    # ==========================

    else:


        st.markdown(
            """
            <style>


            .stApp {

                background:#F8FAFC;

            }



            header[data-testid="stHeader"] {

                background:#F8FAFC;

            }



            div[data-testid="stMetric"] {

                background:white;

                padding:20px;

                border-radius:15px;

            }



            textarea {

                border-radius:12px;

            }



            div[data-testid="stFileUploader"] {

                background:white;

                padding:15px;

                border-radius:15px;

            }



            button {

                border-radius:12px !important;

            }



            </style>

            """,

            unsafe_allow_html=True

        )