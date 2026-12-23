
import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LEGAL_DATA_FILE = BASE_DIR / "legal_data" / "legal_topics.json"


# Common words that do not identify a legal topic
STOP_WORDS = {
    "what", "are", "the", "is", "a", "an",
    "of", "in", "for", "to", "and", "can",
    "how", "do", "does", "i", "my", "me",
    "about", "explain", "tell", "please",
    "women", "woman", "rights", "law", "laws",
    "available", "need", "want", "get", "know",
    "have", "has", "had", "should", "could"
}


# Related words and alternative expressions
SYNONYMS = {
    "harassment": ["sexual harassment", "posh", "misconduct"],
    "workplace": ["office", "work", "employment"],
    "violence": ["abuse", "domestic abuse", "assault"],
    "marriage": ["wedding", "marital", "spouse"],
    "property": ["assets", "land", "ownership"],
    "inheritance": ["succession", "property", "heir"],
    "dowry": ["dowry demand", "dowry harassment"],
    "aid": ["legal assistance", "free lawyer", "legal help"],
    "threatens": ["threat", "abuse", "violence"],
    "threatening": ["threat", "abuse", "violence"],
    "beating": ["physical abuse", "domestic violence"],
    "lawyer": ["legal aid", "legal assistance"],
    "boss": ["employer", "workplace"],
    "inappropriate": ["sexual harassment", "misconduct"],
}


# Expressions that can indicate a particular legal topic
PHRASE_MAPPINGS = {
    "husband threatens": ["domestic violence"],
    "husband beats": ["domestic violence"],
    "physical abuse": ["domestic violence"],
    "domestic abuse": ["domestic violence"],
    "boss behaves": ["workplace sexual harassment"],
    "inappropriate touching": ["workplace sexual harassment"],
    "sexual misconduct": ["workplace sexual harassment"],
    "free lawyer": ["free legal aid"],
    "legal help": ["free legal aid"],
    "property after death": ["inheritance succession"],
}


def load_legal_topics():
    """Load legal topics from the JSON knowledge base."""

    with open(LEGAL_DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data["topics"]


def extract_keywords(text):
    """Extract useful keywords from a sentence."""

    words = re.findall(r"[a-z]+", text.lower())

    return {
        word for word in words
        if len(word) > 2 and word not in STOP_WORDS
    }


def expand_keywords(question):
    """Expand question keywords using synonyms and phrases."""

    question_lower = question.lower()
    expanded_words = extract_keywords(question)

    # Add related words for matching keywords
    for word in list(expanded_words):
        if word in SYNONYMS:
            for synonym in SYNONYMS[word]:
                expanded_words.update(extract_keywords(synonym))

    # Add keywords from recognised expressions
    for phrase, related_terms in PHRASE_MAPPINGS.items():
        if phrase in question_lower:
            for term in related_terms:
                expanded_words.update(extract_keywords(term))

    return expanded_words


def calculate_score(question_words, topic):
    """Calculate topic relevance using weighted keyword matching."""

    score = 0

    # Topic titles are more important than descriptions
    fields = {
        "title": 5,
        "category": 3,
        "law": 3,
        "description": 1
    }

    for field, weight in fields.items():
        field_words = extract_keywords(topic.get(field, ""))

        matching_words = question_words.intersection(field_words)

        score += len(matching_words) * weight

    return score


def search_legal_topics(question):
    """Find legal topics relevant to the user's question."""

    if not question or not question.strip():
        return []

    topics = load_legal_topics()

    question_words = expand_keywords(question)

    if not question_words:
        return []

    results = []

    for topic in topics:

        score = calculate_score(question_words, topic)

        # Ignore topics with no meaningful match
        if score >= 3:
            results.append((score, topic))

    # Sort topics from highest to lowest relevance
    results.sort(key=lambda item: item[0], reverse=True)

    return [topic for score, topic in results]


if __name__ == "__main__":

    topics = load_legal_topics()

    print("Legal topics loaded successfully!")
    print("Total topics:", len(topics))

    test_questions = [
        "What are women's workplace rights?",
        "What protection is available against domestic violence?",
        "What are women's marriage rights?",
        "What are women's property and inheritance rights?",
        "What is dowry harassment?",
        "How can women get free legal aid?",
        "My husband threatens me",
        "I need a free lawyer"
    ]

    for question in test_questions:

        print("\nQuestion:", question)

        results = search_legal_topics(question)

        if results:
            for topic in results:
                print("Found:", topic["title"])
        else:
            print("No matching topic found.")
