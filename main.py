import streamlit as st
import requests

# FastAPI backend URL
BACKEND_URL = "http://127.0.0.1:8000/blogs"

st.set_page_config(page_title="AI Blog Generator", layout="wide")

st.title("📝 Autonomous Blog Generator")
st.write("Generate blogs using FastAPI + LangGraph + LLM backend")

# Input fields
topic = st.text_input("Enter Blog Topic", placeholder="e.g., AI in Healthcare")
#language = st.selectbox("Select Language", ["english", "hindi", "french", "spanish"])
suggested_topic=["AI, ML"]
#topic = st.text_input("Enter Blog Topic", value=suggested_topic or "", placeholder="e.g., AI in Healthcare")
language = st.selectbox("Select Language (optional)", ["", "english", "hindi", "french", "spanish"])

# Submit button
if st.button("Generate Blog"):
    if topic.strip() == "":
        st.warning("Please enter a topic or use the suggested one.")
    else:
        # Prepare request payload depending on conditions
        if language.strip() != "":
            payload = {"topic": topic, "language": language}
        else:
            payload = {"topic": topic}

        try:
            response = requests.post(BACKEND_URL, json=payload)
            if response.status_code == 200:
                data = response.json()
                st.success("Blog generated successfully!")

                # Display blog content only
                blog_data = data.get("data", {})
                try:
                    blog_content = blog_data["blog"]["content"]["content"]
                    blog_title = blog_data["blog"]["content"]["title"]
                    st.subheader(blog_title)
                    st.write(blog_content)
                except Exception:
                    st.write(blog_data)

            else:
                st.error(f"Error {response.status_code}: {response.text}")
        except Exception as e:
            st.error(f"Failed to connect to backend: {e}")
