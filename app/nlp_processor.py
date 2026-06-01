import spacy
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import re
import string

nltk.download('stopwords', quiet=True)
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)

nlp = spacy.load("en_core_web_sm")

def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r'\d+', '', text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def remove_stopwords(text: str) -> str:
    stop_words = set(stopwords.words('english'))
    tokens = word_tokenize(text)
    filtered = [w for w in tokens if w not in stop_words]
    return ' '.join(filtered)

def extract_keywords(text: str) -> list:
    doc = nlp(text)
    keywords = []
    for token in doc:
        if not token.is_stop and not token.is_punct and token.pos_ in ['NOUN', 'VERB', 'ADJ']:
            keywords.append(token.lemma_)
    for ent in doc.ents:
        keywords.append(ent.text.lower())
    return list(set(keywords))

def process_user_input(data: dict) -> dict:
    combined_text = f"""
    I am interested in {data.get('interests', '')}.
    My skills include {data.get('skills', '')}.
    My academic background is in {data.get('education', '')}.
    My career goals are {data.get('goals', '')}.
    Additional information: {data.get('additional', '')}.
    """
    cleaned = clean_text(combined_text)
    no_stopwords = remove_stopwords(cleaned)
    keywords = extract_keywords(combined_text)

    return {
        'raw': combined_text.strip(),
        'cleaned': cleaned,
        'processed': no_stopwords,
        'keywords': keywords
    }