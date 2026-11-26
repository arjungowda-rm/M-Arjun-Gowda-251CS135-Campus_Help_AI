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
| Question | Keyword result<br>(good / okay / bad) | Semantic result<br>(good / okay / bad) | Hybrid result<br>(good / okay / bad) | Winner | One-line reason |
|---|---|---|---|---|---|
| Q1 | good | okay | good | Keyword search | searches for exact match using word similarity |
| Q2 | bad | good | okay | semantic search | searched based on the meaning and gave the best chunk rank1 |
| Q3 | bad | good | okay | semantic search | gave relative to the question and all three chunks were suitable |
| Q4 | bad | okay | okay | semantic search | gave the suitable chunk 2nd rank hybrid gave rank 3 |





