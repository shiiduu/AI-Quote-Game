from sentence_transformers import SentenceTransformer
import numpy as np
from numpy import array
from data_loader import data_loading
import json
import os
from game_logic import setTarget, embed_target, get_random_quote

class EmbeddingEngine:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)

    def embedauthors(self):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        quotes_path = os.path.join(base_dir, 'quotes', 'quotes.json')
        quotes_data = data_loading(quotes_path)
        author_quotes = {}
        for quote in quotes_data:
            author = quote['author']
            text = quote['text']
            if author not in author_quotes:
                author_quotes[author] = []
            author_quotes[author].append(text)

        author_embeddings = {}
        for author, quotes in author_quotes.items():
            embeddings = self.model.encode(quotes)
            averaged = np.mean(embeddings, axis=0)
            author_embeddings[author] = averaged

        with open(os.path.join(base_dir, 'quotes', 'author_embeddings.json'), 'w', encoding='utf-8') as f:
            json.dump({k: v.tolist() for k, v in author_embeddings.items()}, f)

        return author_embeddings


    def calculate_similarity(self,embedding1, embedding2):
        embedding1 = np.array(embedding1)
        embedding2 = np.array(embedding2)
        embeddin1_norm = embedding1 / np.linalg.norm(embedding1)
        embeddin2_norm = embedding2 / np.linalg.norm(embedding2)

        #cosinus similarity gemapped auf 0 bis 1
        cos_sim = np.dot(embeddin1_norm, embeddin2_norm)
        return (cos_sim + 1) / 2

    def find_similar_authors(self, correct_author, n=2):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(base_dir, 'quotes', 'author_embeddings.json'), 'r', encoding='utf-8') as f:
            author_embeddings = json.load(f)
        target_embedding = author_embeddings[correct_author]

        similarities = []
        for author, embedding in author_embeddings.items():
            if author == correct_author:
                continue
            similarity = self.calculate_similarity(target_embedding, embedding)
            similarities.append((author, similarity))

        similarities.sort(key=lambda x: x[1], reverse=True)

        return [author for author, score in similarities[:n]]
