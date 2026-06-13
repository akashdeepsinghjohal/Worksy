import streamlit as st

st.set_page_config(page_title='Worksy', page_icon='🚀')
st.title('Worksy')
st.write('Your Streamlit app is up and running.')

if st.button('Click me'):
    st.success('It works!')

if __name__ == '__main__':
    print('Run this app with: streamlit run app.py')
