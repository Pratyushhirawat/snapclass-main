import streamlit as st

from src.screens.home_screen import home_screen
from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen
from src.components.dialog_auto_enroll import auto_enroll_dialog

VALID_PAGES = ('teacher', 'student')


def main():
    st.set_page_config(
        page_title='SnapClass - Making Attendance faster using AI',
        page_icon="https://i.ibb.co/YTYGn5qV/logo.png"
    )

    # On a fresh load / reload, session_state is empty. Restore the page from the URL (?page=...)
    if 'login_type' not in st.session_state:
        page = st.query_params.get('page')
        st.session_state['login_type'] = page if page in VALID_PAGES else None

    # Keep the URL in sync with the current page so a reload stays on the same page
    current = st.session_state['login_type']
    if current:
        if st.query_params.get('page') != current:
            st.query_params['page'] = current
    else:
        if 'page' in st.query_params:
            del st.query_params['page']

    match st.session_state['login_type']:
        case 'teacher':
            teacher_screen()
        case 'student':
            student_screen()
        case None:
            home_screen()

    join_code = st.query_params.get('join-code')

    if join_code:
        if st.session_state.login_type != 'student':
            st.session_state.login_type = 'student'
            st.rerun()

        if st.session_state.get('is_logged_in') and st.session_state.get('user_role') == 'student':
            auto_enroll_dialog(join_code)

main()
