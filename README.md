#  Quote Guessing Game

A quiz game where players guess who said famous quotes. The twist? Wrong answer choices are **AI-selected** to be plausible alternatives — authors who have a similar "vibe" to the correct one.

![Game Screenshot](ss.png)

##  Goal

Given a famous quote, select the correct author from three choices. The two wrong options aren't random — they're authors who speak in a similar style, making the game genuinely challenging.

##  Features

- Quotes from multiple categories (movies, video games, philosophers, musicians, etc.)
- AI-powered similar author detection
- Local database of pre-computed author embeddings
- Clean Flet-based GUI
- Score tracking

##  Tech Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.10+ |
| UI Framework | Flet |
| Embeddings | sentence-transformers (all-MiniLM-L6-v2) |
| Data Storage | JSON |
| Math Operations | NumPy |

##  How Similar Authors Are Determined

The game uses **semantic embeddings** to find authors with similar speaking styles:

1. **Embedding Generation (One-time setup)**
   - Each author's quotes are fed through a sentence-transformer model
   - The model converts each quote into a 384-dimensional vector
   - All quote vectors for an author are averaged → **Author Embedding**
   - This "vibe vector" captures their tone, topics, and style

2. **Finding Similar Authors (Runtime)**
   - When a quote is selected, we look up the correct author's embedding
   - Compare it to all other author embeddings using **cosine similarity**
   - The two most similar authors become the wrong choices
