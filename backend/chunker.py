def chunk_files(files: list, chunk_size: int = 500):
    chunks = []
    for file in files:
        content = file["content"]
        # Simple character-based chunking
        for i in range(0, len(content), chunk_size):
            chunk = content[i:i + chunk_size]
            chunks.append({
                "text": chunk,
                "source": file["path"],
                "chunk_id": f"{file['path']}_{i}"
            })
    return chunks