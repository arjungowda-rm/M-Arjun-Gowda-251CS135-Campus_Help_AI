from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
#loading the pdf file
loader=PyPDFLoader("data/campus_handbook.pdf")
#since the size of the document is small i am not using lazy loading
documents=loader.load()
#splitting 
splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
chunks=splitter.split_documents(documents)
print (f"Number of chunks created: {len(chunks)}")
print (f"First chunk: {chunks[0].page_content}")
print("\n\n\n")
print (f"Last chunk: {chunks[-1].page_content}")