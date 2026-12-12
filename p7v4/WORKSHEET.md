# Worksheet: retrieval

**Task:** let the assistant answer from the lab's fictional IT knowledge base, citing the article it used.

1. Ask three questions with no retrieval. Mark each answer right or wrong against the articles.
2. Chunk the articles and build the index. Keep the article id and section on every chunk.
3. Answer the same questions from retrieved chunks only, with a citation. Check every citation was actually retrieved.
4. Ask a question no article covers. Make sure the model isn't asked, and the gap is logged.
5. Change an article. Show the stale warning, rebuild, and show the new answer.

**Hand in:** your questions and answers before and after, the gaps log, and the before/after of step 5.
