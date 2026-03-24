# import requests

# def fetch_github_files(repo_url: str):
#     # Convert https://github.com/user/repo to API format
#     parts = repo_url.rstrip("/").split("github.com/")[-1].split("/")
#     owner, repo = parts[0], parts[1]

#     api_url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/HEAD?recursive=1"
#     res = requests.get(api_url)
#     tree = res.json().get("tree", [])

#     code_extensions = [".py", ".js", ".ts", ".java", ".cpp", ".go"]
#     files = []

#     for item in tree:
#         if any(item["path"].endswith(ext) for ext in code_extensions):
#             raw_url = f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/{item['path']}"
#             content = requests.get(raw_url).text
#             files.append({"path": item["path"], "content": content})

#     return files



import requests
import time
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def make_session():
    session = requests.Session()
    
    # Retry up to 3 times on connection errors
    retry = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504]
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    
    return session

def fetch_github_files(repo_url: str, max_files: int = 30):
    parts = repo_url.rstrip("/").split("github.com/")[-1].split("/")
    owner, repo = parts[0], parts[1]

    api_url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/HEAD?recursive=1"

    headers = {
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "code-doc-generator"
    }

    session = make_session()

    # --- Fetch file tree ---
    try:
        res = session.get(
            api_url,
            headers=headers,
            timeout=30,
            verify=False  # disable SSL verification for Windows firewall issues
        )
        res.raise_for_status()
    except Exception as e:
        raise Exception(f"Failed to fetch repo tree: {str(e)}")

    tree = res.json().get("tree", [])

    if not tree:
        raise Exception("Repo tree is empty or repo not found. Check the URL.")

    code_extensions = [".py", ".js", ".ts", ".java", ".cpp", ".go", ".html", ".css"]

    file_items = [
        item for item in tree
        if any(item["path"].endswith(ext) for ext in code_extensions)
        and item.get("type") == "blob"
        and item.get("size", 0) < 30000  # skip files larger than 30KB
    ]

    file_items = file_items[:max_files]
    print(f"Found {len(file_items)} files to fetch")

    files = []
    for i, item in enumerate(file_items):
        raw_url = f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/{item['path']}"
        try:
            response = session.get(
                raw_url,
                timeout=15,
                verify=False  # disable SSL verification
            )
            if response.status_code == 200:
                files.append({
                    "path": item["path"],
                    "content": response.text
                })
                print(f"Fetched ({i+1}/{len(file_items)}): {item['path']}")
            time.sleep(0.2)
        except Exception as e:
            print(f"Skipping {item['path']}: {e}")
            continue

    print(f"Done. Loaded {len(files)} files.")
    return files