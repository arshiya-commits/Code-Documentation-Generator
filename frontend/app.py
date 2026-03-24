# # import streamlit as st
# # import requests

# # BACKEND_URL = "http://localhost:8000"

# # st.title("Code Documentation Generator")
# # st.caption("Paste a GitHub repo link to generate documentation using RAG + AI")

# # # --- Step 1: Load Repo ---
# # st.header("Step 1: Load GitHub Repository")
# # repo_url = st.text_input("GitHub Repo URL", placeholder="https://github.com/user/repo")

# # if st.button("Load Repository"):
# #     with st.spinner("Fetching and indexing code..."):
# #         res = requests.post(f"{BACKEND_URL}/load-repo", json={"repo_url": repo_url})
# #         if res.status_code == 200:
# #             st.success(res.json()["message"])
# #         else:
# #             st.error("Failed to load repo. Check the URL.")

# # # --- Step 2: Generate Docs ---
# # st.header("Step 2: Ask for Documentation")
# # query = st.text_area(
# #     "What do you want documented?",
# #     placeholder="e.g. Explain all the functions in this repo"
# # )

# # if st.button("Generate Documentation"):
# #     with st.spinner("Generating documentation..."):
# #         res = requests.post(f"{BACKEND_URL}/generate-docs", json={"query": query})
# #         if res.status_code == 200:
# #             st.markdown("### Generated Documentation")
# #             st.markdown(res.json()["documentation"])
# #         else:
# #             st.error("Failed to generate docs.")
# import streamlit as st
# import requests

# BACKEND_URL = "http://localhost:8000"

# st.set_page_config(page_title="Code Doc Generator", layout="centered")

# st.title("📄 Code Documentation Generator")
# st.caption("Generate documentation from GitHub repos using RAG + AI")

# # --- Helper Function ---
# def safe_post(url, payload):
#     try:
#         res = requests.post(url, json=payload, timeout=120)
#         return res
#     except requests.exceptions.RequestException as e:
#         return {"error": f"Request failed: {str(e)}"}


# # --- Step 1: Load Repo ---
# st.header("Step 1: Load GitHub Repository")

# repo_url = st.text_input(
#     "GitHub Repo URL",
#     placeholder="https://github.com/user/repo"
# )

# if st.button("Load Repository"):
#     if not repo_url.strip():
#         st.warning("Please enter a valid GitHub repo URL.")
#     else:
#         with st.spinner("Fetching and indexing code..."):
#             res = safe_post(f"{BACKEND_URL}/load-repo", {"repo_url": repo_url})

#             # Handle request failure
#             if isinstance(res, dict):
#                 st.error(res["error"])

#             elif res.status_code == 200:
#                 data = res.json()

#                 if "message" in data:
#                     st.success(data["message"])
#                 elif "error" in data:
#                     st.error(data["error"])
#                 else:
#                     st.warning("Unexpected response from server")
#                     st.write(data)

#             else:
#                 st.error(f"Failed to load repo (Status {res.status_code})")


# # --- Step 2: Generate Docs ---
# st.header("Step 2: Ask for Documentation")

# query = st.text_area(
#     "What do you want documented?",
#     placeholder="e.g. Explain all the functions in this repo"
# )

# if st.button("Generate Documentation"):
#     if not query.strip():
#         st.warning("Please enter a query.")
#     else:
#         with st.spinner("Generating documentation..."):
#             res = safe_post(
#                 f"{BACKEND_URL}/generate-docs",
#                 {"query": query}
#             )

#             # Handle request failure
#             if isinstance(res, dict):
#                 st.error(res["error"])

#             elif res.status_code == 200:
#                 data = res.json()

#                 st.markdown("### 📘 Generated Documentation")

#                 # ✅ Success case
#                 if "documentation" in data:
#                     st.markdown(data["documentation"])

#                 # ❌ Backend error case
#                 elif "error" in data:
#                     st.error(data["error"])

#                 # ⚠️ Unexpected case
#                 else:
#                     st.warning("Unexpected response from server")
#                     st.write(data)

#                 # 🧠 Debug info (optional, can remove later)
#                 with st.expander("🔍 Debug Response"):
#                     st.json(data)

#             else:
#                 st.error(f"Failed to generate docs (Status {res.status_code})")
import streamlit as st
import requests

BACKEND_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Code Doc Generator",
    page_icon="📄",
    layout="wide"
)

# --- Sidebar ---
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/document--v1.png", width=80)
    st.title("How to Use")
    st.markdown("---")

    st.markdown("### Step 1 — Load Repo")
    st.info(
        "Paste any **public GitHub repository URL** in the input box and click "
        "**Load Repository**. The app will fetch the code files and index them."
    )

    st.markdown("### Step 2 — Ask a Question")
    st.success(
        "Type what you want documented — for example:\n\n"
        "- *Explain all functions in this repo*\n"
        "- *What does the JavaScript code do?*\n"
        "- *Summarize the CSS styles used*"
    )

    st.markdown("### Step 3 — Read the Docs")
    st.warning(
        "Click **Generate Documentation** and wait ~30 seconds. "
        "The AI will read the relevant code and write documentation for you."
    )

    st.markdown("---")
    st.markdown("### Supported File Types")
    st.markdown("``.py`` ``.js`` ``.ts`` ``.html`` ``.css`` ``.java`` ``.cpp`` ``.go``")

    st.markdown("---")
    st.markdown("### Tips")
    st.markdown(
        "- Use **small to medium** repos for faster results\n"
        "- Be **specific** in your query for better output\n"
        "- If generation fails, **wait 30 seconds** and retry\n"
        "- Max **30 files** are loaded per repo"
    )

    st.markdown("---")
    st.caption("Built with FastAPI + ChromaDB + HuggingFace + Streamlit")

# --- Main Area ---
st.title("📄 Code Documentation Generator")
st.caption("Powered by RAG — Retrieval Augmented Generation")
st.markdown("---")

# --- Session state to track if repo is loaded ---
if "repo_loaded" not in st.session_state:
    st.session_state.repo_loaded = False
if "loaded_repo_url" not in st.session_state:
    st.session_state.loaded_repo_url = ""

# --- Step 1 ---
col1, col2 = st.columns([3, 1])
with col1:
    st.subheader("Step 1 — Load a GitHub Repository")
    repo_url = st.text_input(
        "GitHub Repo URL",
        placeholder="https://github.com/user/repo",
        label_visibility="collapsed"
    )

with col2:
    st.subheader(" ")
    load_btn = st.button("🔄 Load Repository", use_container_width=True)

if load_btn:
    if not repo_url.strip():
        st.warning("Please enter a GitHub URL first.")
    else:
        with st.spinner("Fetching files and building index... please wait"):
            try:
                res = requests.post(
                    f"{BACKEND_URL}/load-repo",
                    json={"repo_url": repo_url},
                    timeout=180
                )
                data = res.json()
                if "error" in data:
                    st.error(f"❌ {data['error']}")
                    st.session_state.repo_loaded = False
                else:
                    st.success(f"✅ {data['message']}")
                    st.session_state.repo_loaded = True
                    st.session_state.loaded_repo_url = repo_url
            except requests.exceptions.ConnectionError:
                st.error("❌ Cannot connect to backend. Make sure FastAPI is running on port 8000.")
            except Exception as e:
                st.error(f"❌ Unexpected error: {str(e)}")

# Show loaded repo status
if st.session_state.repo_loaded:
    st.info(f"📦 Repo loaded: `{st.session_state.loaded_repo_url}`")

st.markdown("---")

# --- Step 2 ---
st.subheader("Step 2 — Generate Documentation")

# Example query buttons
st.markdown("**Quick queries — click to use:**")
qcol1, qcol2, qcol3 = st.columns(3)

query_input = ""

with qcol1:
    if st.button("📋 Explain all functions", use_container_width=True):
        st.session_state.query = "Explain all the functions in this repository"
with qcol2:
    if st.button("🎨 Summarize CSS styles", use_container_width=True):
        st.session_state.query = "Summarize the CSS styles used in this project"
with qcol3:
    if st.button("⚙️ What does JS do?", use_container_width=True):
        st.session_state.query = "What does the JavaScript code do in this project?"

# Initialize session query if not set
if "query" not in st.session_state:
    st.session_state.query = ""

query = st.text_area(
    "Or type your own query:",
    value=st.session_state.query,
    placeholder="e.g. Generate documentation for the age calculator project",
    height=100
)

gen_btn = st.button("📝 Generate Documentation", use_container_width=True, type="primary")

if gen_btn:
    if not query.strip():
        st.warning("Please enter a query first.")
    elif not st.session_state.repo_loaded:
        st.warning("Please load a repository first using Step 1.")
    else:
        with st.spinner("AI is reading the code and writing documentation..."):
            try:
                res = requests.post(
                    f"{BACKEND_URL}/generate-docs",
                    json={"query": query},
                    timeout=120
                )
                data = res.json()

                if "error" in data:
                    st.error(f"❌ {data['error']}")

                elif "documentation" in data:
                    st.markdown("---")
                    st.subheader("📘 Generated Documentation")

                    # Display in a nice container
                    with st.container():
                        st.markdown(data["documentation"])

                    # Download button
                    st.download_button(
                        label="⬇️ Download Documentation",
                        data=data["documentation"],
                        file_name="documentation.md",
                        mime="text/markdown"
                    )

                    # Debug expander
                    with st.expander("🔍 Debug Info"):
                        st.json(data)
                else:
                    st.warning("Unexpected response")
                    st.json(data)

            except requests.exceptions.ConnectionError:
                st.error("❌ Cannot connect to backend. Make sure FastAPI is running on port 8000.")
            except Exception as e:
                st.error(f"❌ Unexpected error: {str(e)}")