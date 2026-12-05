# Campus help AI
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

<br><br><br>
<h1>STAGE 3</h1><br>
=>used Fast API to build the backend application <br>
=>used llama 3.2 run locally for generation <br>
=>tested my backend and the model using "unicorn backend:app --reload" <br>
<img width="2048" height="830" alt="image" src="https://github.com/user-attachments/assets/089ae667-552e-494b-9b75-d257816afe32" />
=> the chunkid is not shown so made a stricter prompt<br>
=>after changing the prompt the answer was<br>
<img width="2040" height="776" alt="image" src="https://github.com/user-attachments/assets/75210e17-f156-45be-b14b-0fc9899b7064" />
<br>
=>changed the prompt from: <br>
"You are CampusHelp AI. Answer the student's question using ONLY the provided
context. Cite the Chunk ID(s) used. If the answer is not in the context, reply: 'I could
not find this information in the campus handbook." <br>
to:
<br>
"You are CampusHelp AI.
Rules:
1. Use ONLY the provided context.
2. Do NOT use outside knowledge.
3. Every answer MUST end with the Chunk ID(s) used.
4. If information is missing, answer exactly:
'I could not find this information in the campus handbook.'" <br>

<h1>STAGE 4</h1><br>
=>built a demo minimal Streamlit application that sends the query and the search mode to the backend.<br>
=>the application then retrieves the answer and then displays it with the source chunks 
<img width="2880" height="1800" alt="image" src="https://github.com/user-attachments/assets/e0241dde-fd72-4927-adc9-0beebc46d6f6" />
=>first ran "uvicorn backend:app --reload" in one terminal and "streamlit run app.py" in the other
<br>
=> The required screenshots are in the screenshots folder.
<br><br>
<h1>VIDEO DEMONSTRATION</h1>
<br>
https://drive.google.com/drive/folders/1isgpuK-EBpLXN_4tz_IZsuV0451kKXyB?usp=sharing
