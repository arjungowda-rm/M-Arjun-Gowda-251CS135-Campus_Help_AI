<h1>STAGE 1</h1>
<br>
=>used pypdf loader to load the pdf
<br>
=>used RecurciveCharacterTextSplitter to split it into chunks
<br>
    *chunck size=500
<br>
    *chunk overlap=50

<img width="1452" height="772" alt="image" src="https://github.com/user-attachments/assets/686c0e08-abc5-4b67-8e6d-98dd8fc370e7" />
<br>
=>indexing the chunks
<br>
=>embedding the chunks using huggingface embeddings
<br>
=>storing in the chroma db
<br>
=>used rank_bm25 to store for keyword search 
<br>
<br>
<br>
<h1>STAGE 2</h1>
<br>
=>wrote functions for keyword search , semantic search and hybrid search using reciprocal rank fussion
<br>
## Search Results

| Question | Keyword result | Semantic result | Hybrid result | Winner | One-line reason |
|---|---|---|---|---|---|
| Q1 | Good | Okay | Good | Keyword search | Matched the exact words in the question. |
| Q2 | Bad | Good | Okay | Semantic search | Found the most relevant chunk by meaning and ranked it first. |
| Q3 | Bad | Good | Okay | Semantic search | Retrieved suitable chunks and ranked the most relevant one first. |
| Q4 | Bad | Okay | Okay | Semantic search | Ranked the suitable chunk second, while hybrid ranked it third. |




