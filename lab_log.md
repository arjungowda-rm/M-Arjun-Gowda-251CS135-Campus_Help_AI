<h2>Q1. Give one example where No RAG hallucinated, and explain how RAG fixed it.
</h2> <br>
ANS: When i asked the AI "What are the courses in B.Tech first year" <br>
=>no rag hallucinated and gave me a list of courses which included things not thought in NITK a clear case of hallucination. 
<br>
<img width="2880" height="1800" alt="Screenshot 2026-11-28 143324" src="https://github.com/user-attachments/assets/a33fa2a1-294a-4fc5-91ec-1634784b85bd" />

=> but when i put the search mode to hybrid it gave me a proper NITK specific answer 
<img width="2880" height="1800" alt="Screenshot 2026-11-28 143403" src="https://github.com/user-attachments/assets/2edfd791-8cca-4902-89d3-0699f49f1d3a" />
<br>
=>How RAG solved this <br>
    #With RAG we give a model context from which it will retrieve a definite answer related to the query but where as without rag since the model does not have the information required to answer the query it hallucinates and gives wrong answers as seen in the above case. <br>
<br>
<br>
<h2>Q2. Where did Keyword beat Semantic? Where did Semantic beat Keyword? How did Hybrid perform?</h2> <br>
ANS: <br> =>keyword beat semantic where i ask question regarding a specific term already existing in the source <br>
=>semantic beat keyword whenever i asked it questions not directly pointing out to a specific term . In some of these cases it is observed that keyword search fails to retrieve the proper chunks .
<br>
=>hybrid performed somewhere between the two it can be said that hybrid search is indeed the safer option after looking at the advantages and disadvantages of the keyword and semantic search.
<img width="1674" height="1394" alt="image" src="https://github.com/user-attachments/assets/56d09025-53fa-4342-a03c-8d03a2c7b8dc" />
<br>
## Search Results

| Question | Keyword result | Semantic result | Hybrid result | Winner | One-line reason |
|---|---|---|---|---|---|
| Q1 | Good | Okay | Good | Keyword search | Matched the exact words in the question. |
| Q2 | Bad | Good | Okay | Semantic search | Found the most relevant chunk by meaning and ranked it first. |
| Q3 | Bad | Good | Okay | Semantic search | Retrieved suitable chunks and ranked the most relevant one first. |
| Q4 | Bad | Okay | Okay | Semantic search | Ranked the suitable chunk second, while hybrid ranked it third. |
<br><br><br>
<h2>Q3. Did the app safely refuse the unanswerable question? Why or why not?</h2>
<br>
ANS. Yes the app refused to answer unanswerable questions?
<img width="2880" height="1800" alt="image" src="https://github.com/user-attachments/assets/8a001828-ba4e-4de4-baf3-e6d6318df565" />
<br>
=>Well this is simply because there is no reference to this in the handbook and our prompt restricts the model from answering such questions 😒<br>

<br><br><br>

<h1>READING OUTCOME</h1>
=>Campushelp AI utilizes naive rag techinque.<br>
=>We used the same flow of operations as mentioned in the paper <br>
.            #indexing=loading(pypdfloader), chuncking(recurcivetextsplitter), encoding and storing in vector db(chromaDB).<br>
.            #retrieval=encoding the query, searching the vectordb <br>
.            #generation=prompt generation, and asking the LLM<br>
