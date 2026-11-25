
#stage 1
#loading ,chuubking,embedding and indexing the document

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
#loading the pdf file
loader=PyPDFLoader("data/campus_handbook.pdf")
#since the size of the document is small i am not using lazy loading
documents=loader.load()
#splitting 
splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
chunks=splitter.split_documents(documents)
#creating the chunck ids
chunk_ids=[f"chunk_{i}" for i in range(len(chunks))]
for chunk,chunk_id in zip(chunks,chunk_ids):
    chunk.metadata["chunk_id"]=chunk_id
#creating the embeddings
embeddings=HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
#loading to the vector store 
vector_store=Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    ids=chunk_ids,
    collection_name="campus_handbook",
    persist_directory="data/chroma_db"
)
#indexing using BM25
from rank_bm25 import BM25Okapi
tokenized_chunks=[
    chunk.page_content.split() for chunk in chunks
    ]
bm25_index=BM25Okapi(tokenized_chunks)
#printing total number of chunks
print(f"Total number of chunks: {len(chunks)}")


#stage 2
#searching functions

#Keyword search function
def keyword_search(query,k=3):
    tokenized_query=query.lower().split()
    scores=bm25_index.get_score(tokenized_query)
    #getting the top k results
    top_indices=sorted(range(len(scores)),key=lambda i:scores[i],reverse=True)[:k]
    results=[chunks[i] for i in top_indices]
    return results

