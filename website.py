import streamlit as st
st.title("DATA ENTRY")
name=st.text_input("enter name")
fname=st.text_input("enter father's name")
address=st.text_area("enter address")
mob=st.text_input("enter  mobile no.")
branch=st.selectbox("Enter the branch,",["CSE","ME","CE","EE"])
button=st.button("Done")

if button:
    st.markdown(
        f"""
<b>Name:</b> {name}&nbsp;&nbsp;&nbsp;
<b>Father Name: </b>{fname}&nbsp;&nbsp;&nbsp;
<b>Address: </b>{address}&nbsp;
        """,
        unsafe_allow_html=True
    )
