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
    #With RAG we give a model context from which it will retrieve a definite answer related to the query but where as without rag since the model not have the information it will hallucinate and give wrong answer as seen in the above case.<br>
