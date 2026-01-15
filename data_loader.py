import json
import sys

def data_loading(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        data = json.load(file)
        quotes = data.get("quotes", [])
        for quote in quotes:
            if not all(key in quote and quote[key] for key in ["text", "author", "source", "category"]):
                print("JSON irgendwo falsch")
                sys.exit()
    return quotes