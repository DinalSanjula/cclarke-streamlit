import streamlit as st
from transformers import pipeline
from PIL import Image

st.set_page_config(page_title="AI Summarization Tool")


@st.cache_resource
def load_captioning_model():
    return pipeline("image-to-text", model="Salesforce/blip-image-captioning-base")

# summarizer_model = load_model()
# st.title("Text Summarization Tool")

st.title("Image Captioning Tool")
captioning_model = load_captioning_model()

col1,col2 = st.columns([2,1])

with col1:
    uploaded_image = st.file_uploader("Upload an Image", type=["png","jpg","jpeg"])
    caption_generator = Image.open

with col2:

    st.markdown("Powered by C Clarke Institute Students ")


with col2:
    st.markdown("Powered by Dinal Sanjula")



if uploaded_image and caption_generator:
    with st.spinner("Generating Captions...."):
        image = Image.open(uploaded_image).convert('RGB')
        st.image(image,use_container_width=True)
        result= captioning_model(image)
        gen_text = result[0]['generated_text']
        st.markdown(gen_text)


elif uploaded_image:
    st.warning("Please Upload an image to Captioning")

