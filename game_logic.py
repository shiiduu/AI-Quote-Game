import random
from data_loader import data_loading
from sentence_transformers import SentenceTransformer

def get_random_quote():
    quotes_data = data_loading('quotes/quotes.json')
    return random.choice(quotes_data)

def setTarget():
    random_quote = get_random_quote()
    target_author = random_quote['author']
    return target_author

def embed_target(random_quote):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    quote_text = random_quote['text']
    target_embedding = model.encode([quote_text])[0]
    return target_embedding


def build_choices(correct_author, embedding_engine):
    similar_authors = embedding_engine.find_similar_authors(correct_author, n=2)
    choices = [correct_author] + similar_authors
    random.shuffle(choices)
    return choices


def round_manager(embedding_engine):
    random_quote = get_random_quote()

    correct_author = random_quote['author']
    quote_text = random_quote['text']
    source = random_quote.get('source', 'Unknown')
    category = random_quote.get('category', 'Unknown')

    choices = build_choices(correct_author, embedding_engine)

    print(correct_author, quote_text, category, choices)

    return {
        "quote_text": quote_text,
        "correct_author": correct_author,
        "choices": choices,
        "source": source,
        "category": category
    }

