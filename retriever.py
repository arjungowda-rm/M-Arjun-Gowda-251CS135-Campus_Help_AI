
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
print("\n\n\n")
print(f"Total number of chunks: {len(chunks)}")


#stage 2
#searching functions

#Keyword search function
def keyword_search(query,k=3):
    tokenized_query=query.lower().split()
    scores=bm25_index.get_scores(tokenized_query)
    #getting the top k results
    top_indices=sorted(range(len(scores)),key=lambda i:scores[i],reverse=True)[:k]
    results=[chunks[i] for i in top_indices]
    return results

#semantic search function
def semantic_search(query,k=3):
    results=vector_store.similarity_search(
        query,
        k=k
    )
    return results

#hybrid search function using reciprocal rank fusion
def hybrid_search(query,k=3):
    keyword_results=keyword_search(query,k)
    semantic_results=semantic_search(query,k)
    rrf_scores={}
    #add keyword search results to rrf_scores
    for rank, chunk in enumerate(keyword_results,start=1):
        chunk_id=chunk.metadata["chunk_id"]
        rrf_scores[chunk_id]=rrf_scores.get(chunk_id,0)+1/(rank+60)
    #add semantic search results to rrf_scores
    for rank, chunk in enumerate(semantic_results,start=1):
        chunk_id=chunk.metadata["chunk_id"]
        rrf_scores[chunk_id]=rrf_scores.get(chunk_id,0)+1/(rank+60)
    #sort the results based on rrf_scores
    ranked_ids=sorted(rrf_scores,key=lambda x:rrf_scores[x],reverse=True)[:k]
    #return the corresponding chunks
    chunks_by_id={chunk.metadata["chunk_id"]:chunk for chunk in chunks}
    results=[chunks_by_id[chunk_id] for chunk_id in ranked_ids]
    return results

querys = ["What is Form-12B used for?","What happens if i miss a test because I'mm sick?","Why is there 75% attendence requirement ?","What is the hostel curfew time?"] 

for query in querys:
    print(f"\n\nQuery: {query}\n\n")
    for name, search_function in [
        ("Keyword", keyword_search),
        ("Semantic", semantic_search),
        ("Hybrid", hybrid_search)
    ]:
        print(f"\n--- {name} search ---")

        results = search_function(query, k=3)

        for rank, chunk in enumerate(results, start=1):
            print(f"\nRank: {rank}")
            print("ID:", chunk.metadata["chunk_id"])
            print("Text:", chunk.page_content)