# import requests, os
# from dotenv import load_dotenv
# load_dotenv()

# HF_TOKEN = os.getenv("HF_TOKEN")
# MODEL = "mistralai/Mistral-7B-Instruct-v0.2"

# def generate_docs(context_chunks: list, user_query: str):
#     context = "\n\n".join(context_chunks)
#     prompt = f"""You are a code documentation expert.
# Based on the following code snippets, generate clear documentation.

# Code:
# {context}

# Task: {user_query}

# Documentation:"""

#     response = requests.post(
#         f"https://api-inference.huggingface.co/models/{MODEL}",
#         headers={"Authorization": f"Bearer {HF_TOKEN}"},
#         json={"inputs": prompt, "parameters": {"max_new_tokens": 500}}
#     )
#     result = response.json()
#     if isinstance(result, list):
#         return result[0]["generated_text"].split("Documentation:")[-1].strip()
#     return "Error generating documentation."
# import requests
# import os
# import time
# from dotenv import load_dotenv

# load_dotenv()

# HF_TOKEN = os.getenv("HF_TOKEN")
# MODEL = "mistralai/Mistral-7B-Instruct-v0.2"


# def generate_docs(context_chunks: list, user_query: str):
#     # 🔥 Limit context to avoid token overflow
#     context = "\n\n".join(context_chunks[:3])

#     prompt = f"""You are a code documentation expert.
# Based on the following code snippets, generate clear documentation.

# Code:
# {context}

# Task: {user_query}

# Documentation:"""

#     url = f"https://api-inference.huggingface.co/models/{MODEL}"
#     headers = {"Authorization": f"Bearer {HF_TOKEN}"}

#     # 🔁 Retry mechanism (handles model loading)
#     for attempt in range(3):
#         try:
#             response = requests.post(
#                 url,
#                 headers=headers,
#                 json={
#                     "inputs": prompt,
#                     "parameters": {"max_new_tokens": 500}
#                 },
#                 timeout=60
#             )

#             result = response.json()

#             # 🔍 DEBUG (VERY IMPORTANT)
#             print("HF RESPONSE:", result)

#             # ✅ Success case
#             if isinstance(result, list):
#                 text = result[0].get("generated_text", "")
#                 return text.split("Documentation:")[-1].strip()

#             # ⏳ Model loading case
#             if "error" in result and "loading" in result["error"].lower():
#                 wait_time = result.get("estimated_time", 5)
#                 print(f"Model loading... retrying in {wait_time}s")
#                 time.sleep(wait_time)
#                 continue

#             # ❌ Other HF errors
#             if "error" in result:
#                 return f"HuggingFace Error: {result['error']}"

#             # ❓ Unexpected response
#             return f"Unexpected response: {result}"

#         except Exception as e:
#             print("Request failed:", str(e))
#             return f"Request failed: {str(e)}"

#     return "Model failed after multiple retries. Try again later."
# import requests
# import os
# import time
# from dotenv import load_dotenv

# load_dotenv()

# HF_TOKEN = os.getenv("HF_TOKEN")
# MODEL = "mistralai/Mistral-7B-Instruct-v0.2"


# def generate_docs(context_chunks: list, user_query: str):
#     context = "\n\n".join(context_chunks[:3])  # limit size

#     prompt = f"""You are a code documentation expert.
# Based on the following code snippets, generate clear documentation.

# Code:
# {context}

# Task: {user_query}

# Documentation:"""

#     url = f"https://router.huggingface.co/hf-inference/models/{MODEL}"
#     headers = {"Authorization": f"Bearer {HF_TOKEN}"}

#     for _ in range(3):
#         try:
#             response = requests.post(
#                 url,
#                 headers=headers,
#                 json={
#                     "inputs": prompt,
#                     "parameters": {"max_new_tokens": 500}
#                 },
#                 timeout=60
#             )

#             result = response.json()
#             print("HF RESPONSE:", result)

#             # ✅ Success
#             if isinstance(result, list):
#                 text = result[0].get("generated_text", "")
#                 return text.split("Documentation:")[-1].strip()

#             # ⏳ Model loading
#             if "error" in result and "loading" in result["error"].lower():
#                 time.sleep(5)
#                 continue

#             # ❌ Other errors
#             if "error" in result:
#                 return f"HuggingFace Error: {result['error']}"

#             return f"Unexpected response: {result}"

#         except Exception as e:
#             return f"Request failed: {str(e)}"

#     return "Model failed after retries."
# import requests
# import os
# import time
# from dotenv import load_dotenv

# load_dotenv()

# HF_TOKEN = os.getenv("HF_TOKEN")
# MODEL = "mistralai/Mistral-7B-Instruct-v0.2"


# def generate_docs(context_chunks: list, user_query: str):
#     context = "\n\n".join(context_chunks[:3])

#     prompt = f"""You are a code documentation expert.
# Based on the following code snippets, generate clear documentation.

# Code:
# {context}

# Task: {user_query}

# Documentation:"""

#     url = f"https://router.huggingface.co/hf-inference/models/{MODEL}"
#     headers = {"Authorization": f"Bearer {HF_TOKEN}"}

#     for _ in range(3):
#         try:
#             response = requests.post(
#                 url,
#                 headers=headers,
#                 json={
#                     "inputs": prompt,
#                     "parameters": {"max_new_tokens": 500}
#                 },
#                 timeout=60
#             )

#             # 🔍 DEBUG raw response
#             print("STATUS:", response.status_code)
#             print("RAW RESPONSE:", response.text[:500])

#             # ❌ Handle non-200 responses
#             if response.status_code != 200:
#                 return f"HTTP Error {response.status_code}: {response.text}"

#             # ✅ Safe JSON parsing
#             try:
#                 result = response.json()
#             except Exception:
#                 return f"Invalid JSON response: {response.text[:200]}"

#             print("HF JSON:", result)

#             # ✅ Success
#             if isinstance(result, list):
#                 text = result[0].get("generated_text", "")
#                 return text.split("Documentation:")[-1].strip()

#             # ⏳ Model loading
#             if "error" in result and "loading" in result["error"].lower():
#                 time.sleep(5)
#                 continue

#             # ❌ Other errors
#             if "error" in result:
#                 return f"HuggingFace Error: {result['error']}"

#             return f"Unexpected response: {result}"

#         except Exception as e:
#             return f"Request failed: {str(e)}"

#     return "Model failed after retries."
# import os
# from groq import Groq
# from dotenv import load_dotenv

# load_dotenv()

# client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# def generate_docs(context_chunks: list, user_query: str):
#     context = "\n\n".join(context_chunks[:3])

#     prompt = f"""You are a code documentation expert.
# Based on the following code snippets, generate clear documentation.

# Code:
# {context}

# Task: {user_query}

# Documentation:"""

#     try:
#         response = client.chat.completions.create(
#             model="llama3-70b-8192",
#             messages=[
#                 {"role": "user", "content": prompt}
#             ]
#         )

#         return response.choices[0].message.content

#     except Exception as e:
#         return f"Groq Error: {str(e)}"

import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_docs(context_chunks: list, user_query: str):
    context = "\n\n".join(context_chunks[:3])

    prompt = f"""You are a code documentation expert.
Based on the following code snippets, generate clear documentation.

Code:
{context}

Task: {user_query}

Documentation:"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # ✅ updated model
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Groq Error: {str(e)}"