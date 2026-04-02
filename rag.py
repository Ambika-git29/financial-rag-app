from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from PyPDF2 import PdfReader

# Load model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Create FAISS index
index = faiss.IndexFlatL2(384)

# Store chunks
documents = []

# Extract text from PDF
def extract_text(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text

# Split into chunks
def chunk_text(text, size=500):
    return [text[i:i+size] for i in range(0, len(text), size)]

# Index document
def index_document(file_path):
    text = extract_text(file_path)
    chunks = chunk_text(text)
    
    embeddings = model.encode(chunks)
    index.add(np.array(embeddings))
    
    documents.extend(chunks)

# Search
def search(query):
    q_emb = model.encode([query])
    D, I = index.search(np.array(q_emb), 5)
    
    return [documents[i] for i in I[0] if i < len(documents)]