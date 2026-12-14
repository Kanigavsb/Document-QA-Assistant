
def chunk_documents(documents):

    chunks = []

    for doc in documents:

        text = doc["text"]
        source = doc["source"]

        sections = text.split("## ")

        for section in sections:

            section = section.strip()

            if section:

                chunks.append({
                    "text": section,
                    "source": source
                })

    return chunks
