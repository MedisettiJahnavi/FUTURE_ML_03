from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def calculate_similarity(job_desc, resumes):
    
    if not resumes:
        return []
    
    documents = [job_desc] + resumes

    tfidf = TfidfVectorizer(stop_words='english')

    matrix = tfidf.fit_transform(documents)

    similarity_scores = cosine_similarity(
        matrix[0:1],
        matrix[1:]
    )

    return similarity_scores[0]