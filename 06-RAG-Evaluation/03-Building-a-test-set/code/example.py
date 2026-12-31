# pip install pandas tqdm
import os, json, random
import pandas as pd
from tqdm import tqdm

def load_documents(index_path):
    """Load a CSV of document_id, text for validation"""
    return pd.read_csv(index_path).set_index('document_id')

def validate_test_set(test_path, docs_df):
    """Check that every source_id in the test set exists in the document index"""
    with open(test_path, 'r', encoding='utf-8') as f:
        test_set = json.load(f)
    missing = []
    for entry in tqdm(test_set, desc='Validating'):
        for src in entry.get('source_ids', []):
            if src not in docs_df.index:
                missing.append((entry['query'], src))
    if missing:
        print(f"Found {len(missing)} missing source IDs:")
        for q, sid in missing[:10]:
            print(f"  Query: {q}\n  Missing source: {sid}\n")
    else:
        print('All source IDs are valid.')

if __name__ == '__main__':
    # Paths can be set via environment variables for flexibility
    TEST_SET = os.getenv('RAG_TEST_SET', 'test_set.json')
    DOC_INDEX = os.getenv('DOC_INDEX_CSV', 'documents.csv')
    docs = load_documents(DOC_INDEX)
    validate_test_set(TEST_SET, docs)
