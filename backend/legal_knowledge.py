
import json
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
LEGAL_DATA_FILE = BASE_DIR / "legal_data" / "legal_topics.json"


# Words that do not help identify a legal topic
STOP_WORDS = {
    "what", "are", "the", "is", "a", "an",
    "of", "in", "for", "to", "and", "can",
    "how", "do", "does", "i", "my", "me",
    "about", "explain", "tell", "please",
    "women", "woman", "rights", "law", "laws"
}


# Related words used by people when asking questions
SYNONYMS = {
    "harassment": ["sexual harassment", "posh"],
    "workplace": ["office", "work"],
    "violence": ["abuse", "domestic abuse"],
    "marriage": ["wedding", "marital"],
    "property": ["assets", "land"],
    "inheritance": ["succession", "property"],
    "dowry": ["dowry demand", "dowry harassment"],
    "aid": ["legal assistance", "free lawyer"],
}


def load_legal_topics():

    with open(LEGAL_DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data["topics"]


def extract_keywords(text):

    words = re.findall(r"[a-z]+", text.lower())

    return {
        word for word in words
        if len(word) > 2 and word not in STOP_WORDS
    }


def search_legal_topics(question):

    topics = load_legal_topics()

    question_words = extract_keywords(question)

    # Expand the question with related terms
    expanded_words = set(question_words)

    for word in question_words:
        if word in SYNONYMS:
            for synonym in SYNONYMS[word]:
                expanded_words.update(extract_keywords(synonym))

    results = []

    for topic in topics:

        searchable_text = (
            topic["title"] + " " +
            topic["category"] + " " +
            topic["law"] + " " +
            topic["description"]
        )

        topic_words = extract_keywords(searchable_text)

        # Count matching keywords
        score = len(expanded_words.intersection(topic_words))

        if score > 0:
            results.append((score, topic))

    # Highest-scoring topics appear first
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
        "How can women get free legal aid?"
    ]

    for question in test_questions:

        print("\nQuestion:", question)

        results = search_legal_topics(question)

        if results:
            for topic in results:
                print("Found:", topic["title"])
        else:
            print("No matching topic found.")
