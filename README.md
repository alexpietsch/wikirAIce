# wikirAIce

An automatic version of the game **Wiki Race** (also known as **Wikipedia Race**), powered by AI embeddings.

## Idea

In Wiki Race, you start on one Wikipedia page and try to reach a target page by clicking links.  
This project automates that process: it selects the next link based on semantic similarity to the target topic.

## How it works

1. Start from a predefined Wikipedia URL.
2. Extract valid internal wiki links from the page.
3. Compare each link text to the target topic using sentence embeddings.
4. Pick the most similar link.
5. Repeat until the target page is reached.

## Tech Stack

- Python
- Model: all-MiniLM-L6-v2
- `sentence_transformers`
- `requests`
- `beautifulsoup4`

## Project Structure

- `main.py` – main loop for the automated race
- `modules/request_page.py` – requests and caches Wikipedia pages
- `modules/parse_links.py` – extracts valid wiki links
- `modules/embedding_compare.py` – embedding similarity logic

## Setup

### Bash

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
````

### Fish
```fish
python3 -m venv venv
source venv/bin/activate.fish
pip install -r requirements.txt
```

## Run

```
python3 main.py
```

## Notes
* A local cache/ directory is used to speed up repeated requests.
* This is a small demo project for an AI-related technical application.
* The solution is intentionally simple and not production-ready.
