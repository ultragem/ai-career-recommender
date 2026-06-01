import json
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from nlp_processor import process_user_input
import os
import pickle

MODEL_NAME = 'all-MiniLM-L6-v2'
CAREERS_PATH = 'data/careers.json'
CACHE_PATH = 'models/career_embeddings.pkl'

model = SentenceTransformer(MODEL_NAME)

def load_careers() -> list:
    with open(CAREERS_PATH, 'r') as f:
        data = json.load(f)
    return data['careers']

def build_career_text(career: dict) -> str:
    return f"""
    {career['title']}.
    {career['description']}
    Skills: {', '.join(career['skills'])}.
    Traits: {', '.join(career['traits'])}.
    Education: {', '.join(career['education'])}.
    """

def get_career_embeddings(careers: list) -> np.ndarray:
    if os.path.exists(CACHE_PATH):
        with open(CACHE_PATH, 'rb') as f:
            return pickle.load(f)

    texts = [build_career_text(c) for c in careers]
    embeddings = model.encode(texts, show_progress_bar=False)

    with open(CACHE_PATH, 'wb') as f:
        pickle.dump(embeddings, f)

    return embeddings

def recommend_careers(user_data: dict, top_n: int = 5) -> list:
    careers = load_careers()
    career_embeddings = get_career_embeddings(careers)

    processed = process_user_input(user_data)
    user_embedding = model.encode([processed['processed']])

    similarities = cosine_similarity(user_embedding, career_embeddings)[0]

    top_indices = np.argsort(similarities)[::-1][:top_n]

    results = []
    for idx in top_indices:
        career = careers[idx]
        results.append({
            'title': career['title'],
            'description': career['description'],
            'skills': career['skills'],
            'traits': career['traits'],
            'education': career['education'],
            'match_score': round(float(similarities[idx]) * 100, 2),
            'keywords_matched': processed['keywords']
        })

    return results