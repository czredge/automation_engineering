# P2-V15 lab: answer questions from lab documents (RAG)

Everything here is fictional lab data. Index only documents every user of the tool is allowed to read, and never documents containing secrets.

## Setup (Ubuntu 24.04 lab VM)

```bash
python3 -m venv ~/rag-venv && source ~/rag-venv/bin/activate
pip install spacy numpy scikit-learn anthropic
python -m spacy download en_core_web_lg      # ~400 MB of word vectors
```

If `spacy download` can't reach the network, download `en_core_web_lg-3.8.0-py3-none-any.whl` from the spaCy models releases page on GitHub and `pip install` the file.

## Run

```bash
python3 rag_lab.py index docs/
python3 rag_lab.py search "I forgot my password, how do I get back in?" --mode keyword
python3 rag_lab.py search "I forgot my password, how do I get back in?" --mode semantic
python3 rag_lab.py search "I forgot my password, how do I get back in?"      # hybrid (default)
python3 rag_lab.py eval questions.txt
python3 rag_lab.py ask "I forgot my password, how do I get back in?" --dry-run
export ANTHROPIC_API_KEY=...   # only with approval; lab data only
python3 rag_lab.py ask "I forgot my password, how do I get back in?"
```

## Results from production (Ubuntu 24.04, spaCy 3.8, en_core_web_lg 3.8.0)

```text
indexed 17 sections from docs/  vectors: 17 x 300
keyword   top-1 4/8   top-3 8/8
semantic  top-1 6/8   top-3 7/8
hybrid    top-1 6/8   top-3 8/8
```

## Things to try

- Add your own questions to `questions.txt` (`question|file.md#Section heading`, or `NONE` if the documents can't answer it).
- Change `KEYWORD_WEIGHT` and re-run `eval`. Does a weight that helps these questions help yours?
- Split documents differently (for example, whole files) and compare.
- Edit a document, forget to re-index, and ask about the change. What does the stale index return?
