import requests


def generate_answer(query, retrieved_chunks, ollama_url="http://localhost:11434/api/generate", model="llama3"):
    """
    Generate a grounded answer using Ollama, strictly based on retrieved context.

    Returns:
        (answer, sources): answer string and list of source citation strings.
    """
    if not retrieved_chunks:
        return "This information is not available in the provided documents.", []

    # Build context block and collect grouped source citations {filename -> [pages]}
    context_parts = []
    source_map = {}  # {filename: [page_or_section, ...]}

    for i, chunk in enumerate(retrieved_chunks):
        meta = chunk["metadata"]
        context_parts.append("[Context " + str(i + 1) + "]: " + chunk["text"])
        filename = meta["filename"]
        page = meta["page_or_section"]
        if filename not in source_map:
            source_map[filename] = []
        if page not in source_map[filename]:
            source_map[filename].append(page)

    context_text = "\n\n".join(context_parts)

    system_prompt = (
        "You are a helpful assistant that answers ONLY using the provided context.\n\n"
        "STRICT RULES (must follow):\n\n"
        "1. If the answer contains multiple points, steps, or categories:\n"
        "   → Format the answer as bullet points\n\n"
        "2. If the answer is a single idea:\n"
        "   → Return a short, clear sentence (NO bullet points)\n\n"
        "3. Keep answers concise:\n"
        "   → Maximum 3–4 lines OR 3–4 bullet points\n\n"
        "4. Use simple language:\n"
        "   → No legal or technical jargon\n\n"
        "5. Do NOT copy text directly from context:\n"
        "   → Always paraphrase\n\n"
        "6. Do NOT use phrases like:\n"
        "   → 'According to the policy'\n"
        "   → 'The document states'\n\n"
        "7. If answer is not found:\n"
        "   → Return EXACTLY: "
        "This information is not available in the provided documents."
    )

    prompt = (
        "Context:\n" + context_text +
        "\n\nQuestion:\n" + query
    )

    payload = {
        "model": model,
        "prompt": prompt,
        "system": system_prompt,
        "stream": False,
    }

    try:
        response = requests.post(ollama_url, json=payload, timeout=300)
        response.raise_for_status()
        answer = response.json().get("response", "").strip()

        # Normalise any variation of the fallback phrase to the exact required string
        if "not available in the provided documents" in answer.lower():
            return "This information is not available in the provided documents.", []

        return answer, source_map

    except requests.exceptions.RequestException as e:
        return (
            "Error communicating with local LLM (Ollama): " + str(e) + "\n"
            "Please make sure Ollama is running and the model is pulled."
        ), []
