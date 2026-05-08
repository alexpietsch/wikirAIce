import time
from sentence_transformers import SentenceTransformer

MODEL = "all-MiniLM-L6-v2"

print(f"Loading model {MODEL}...")
model = SentenceTransformer(MODEL)
print("Model loaded.")

def compare_embeddings(links: dict[str, str], target: str, current_page: str) -> dict[str, str]:

    print("\tComparing start")
    start = time.time()

    # Compute embeddings for both lists
    target_embedding = model.encode(target)
    links_embeddings = model.encode(list(links.keys()))

    # Compute cosine similarities
    similarities = model.similarity(target_embedding, links_embeddings)

    max_similarity = -1.0
    max_similarity_link_text = ""
    visited_pages = []
    with open("cache/visited_pages.txt", "r+") as f:
            visited_pages = f.read().splitlines()
    for sentence2 in links.keys():
        if sentence2.lower() == current_page.lower():
            continue
        if sentence2 in visited_pages:
            continue
            
        similarity = similarities[0][list(links.keys()).index(sentence2)]
        if similarity > max_similarity:
            max_similarity = similarity
            max_similarity_link_text = sentence2

    end = time.time()
    print(f"\tComparing done in {end - start:.2f} seconds")

    if current_page:
        with open("cache/visited_pages.txt", "a") as f:
            f.write(current_page + "\n")

    return {
        "link_text": max_similarity_link_text,
        "similarity": max_similarity
    }
