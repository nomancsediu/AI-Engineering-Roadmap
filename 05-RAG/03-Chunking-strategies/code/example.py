# pip install sentence-transformers pinecone-client
import os, json, glob
from sentence_transformers import SentenceTransformer
import pinecone

def load_txt(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def split_semantic(text, max_tokens=500, overlap=100):
    # naive paragraph split; replace with a proper parser for production
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
    chunks, cur = [], []
    cur_len = 0
    for para in paragraphs:
        tokens = len(para.split())
        if cur_len + tokens > max_tokens:
            chunks.append(' '.join(cur))
            # start next chunk with overlap tokens from end of previous
            overlap_text = ' '.join(cur[-overlap:]) if overlap else ''
            cur = overlap_text.split() if overlap_text else []
            cur_len = len(cur)
        cur.extend(para.split())
        cur_len += tokens
    if cur:
        chunks.append(' '.join(cur))
    return chunks

def embed_chunks(chunks, model):
    return model.encode(chunks, show_progress_bar=False).tolist()

# Initialize services
model = SentenceTransformer('all-MiniLM-L6-v2')
pinecone.init(api_key=os.getenv('PINECONE_API_KEY'), environment='us-east1-gcp')
index = pinecone.Index('rag-demo')

for file_path in glob.glob('docs/*.txt'):
    text = load_txt(file_path)
    chunks = split_semantic(text)
    embeddings = embed_chunks(chunks, model)
    to_upsert = []
    for i, (chunk, vec) in enumerate(zip(chunks, embeddings)):
        meta = {'source': os.path.basename(file_path), 'chunk_id': i}
        to_upsert.append((f"{os.path.basename(file_path)}_{i}", vec, meta))
    index.upsert(vectors=to_upsert)
print('Indexing complete')
