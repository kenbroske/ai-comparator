import difflib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from core.file_handler import read_file
from core.ai_model import ai_similarity


def get_differences(text1, text2):
    lines1 = text1.splitlines()
    lines2 = text2.splitlines()

    diff = difflib.ndiff(lines1, lines2)

    results = []

    for line in diff:
        if line.startswith("- "):
            results.append({"type": "removed", "text": line[2:]})
        elif line.startswith("+ "):
            results.append({"type": "added", "text": line[2:]})

    return results


def compare_docs(file1, file2):
    text1 = read_file(file1)
    text2 = read_file(file2)

    # Exact match
    exact_match = text1 == text2

    # TF-IDF
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([text1, text2])
    tfidf_score = cosine_similarity(vectors[0], vectors[1])[0][0]

    # AI similarity
    ai_score = ai_similarity(text1, text2)

    # Differences
    differences = get_differences(text1, text2)

    return {
    "exact_match": exact_match,
    "tfidf_score": tfidf_score,
    "ai_score": ai_score,
    "differences": differences,
    "interpretation": get_interpretation(tfidf_score, ai_score)
}

def get_interpretation(tfidf, ai):
    if ai > 0.9:
        return "🔥 Documents are VERY similar"
    elif ai > 0.6:
        return "⚠️ Documents have some similarity"
    else:
        return "❌ Documents are different"