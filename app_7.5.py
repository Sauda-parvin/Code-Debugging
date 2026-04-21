import streamlit as st
from api_calling_deb import code_debugger
from PIL import Image


# Title
st.title("Code Debugger")
st.markdown("Upload the image of your code error.")
st.divider()

with st.sidebar:
    st.header("Controls")

    # Upload images
    image = st.file_uploader(
        "Upload the photos of your note",
        type=['jpg', 'jpeg', 'png'],
        accept_multiple_files=True
    )
    pil_image = []

    for img in image:
        pil_img = Image.open(img)
        pil_image.append(pil_img)

    # Show images
    if pil_image:
        if len(image) > 3:
            st.error("Upload at max 1 image")
        else:
            st.subheader("Uploaded Image")

           
            for i, img in enumerate(image):
                st.image(img)

    # Difficulty selection
    selected_option = st.selectbox(
        "How you want to solve the problem",
        ("Hints", "Solution with code"),
        index = None
    )

    pressed= st.button("Click the button ti initiate AI", type="primary")

if pressed:
    if not image:
        st.error("You must upload 1 image")
    if not selected_option:
        st.error("You must select an option")
    
    if image and selected_option:

        #Code
         
        with st.container(border=True):
            st.subheader("Your Code")

            #the portion below will be replaced by API call

            with st.spinner("AI is debugging the code for you"):
                debugged_code = code_debugger(pil_image)
                st.markdown(debugged_code)


        