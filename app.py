import streamlit as st
from PIL import Image
from api_calling import finding_issue, give_hints, give_full_code

st.title("Code Debugger")
st.subheader("Upload the image of your code error")
st.divider()


with st.sidebar:
    st.subheader("Controls")
    text = st.text_input ("Describe your Problem or give the error log: ")
    images = st.file_uploader("Uploads the photos of your code:",
                     type=['jpg', 'jpeg', 'png'],
                     accept_multiple_files=True)
    st.subheader("Uploaded Images")
    st.image(images)

    option = st.selectbox("How to solve the problem:",
                 ('Only Hints', 'Full Code Solution'),
                 index=None)
    
    button = st.button("Start Debugging", type="primary")
    if button:
        if not text:
            st.warning("You must describe the problem")
        if not images:
            st.warning("You must upload atleast 1 image!!!")
        if not option:
            st.warning("You must select an option!!!")
    
    #converting to pil images
    pil_images=[]

    for image in images:
        pil_image=Image.open(image)
        pil_images.append(pil_image)


if text and button and images and option:
    with st.container(border=True):
        st.subheader("The error issue:")
        with st.spinner("Finding the issues..."):
            result = finding_issue(text, pil_images)
            st.markdown(result)


    with st.container(border=True):
        st.subheader("The Solution:")
        if option=="Only Hints":
            with st.spinner("Generating the hints..."):
                hints = give_hints(text, pil_images)
                st.markdown(hints)
        else:
            with st.spinner("Generating the Full Solution..."):
                full_code = give_full_code(text, pil_images)
                st.markdown(full_code)