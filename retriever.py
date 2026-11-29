
from sklearn.feature_extraction.text import (
    TfidfVectorizer
)

from sklearn.metrics.pairwise import (
    cosine_similarity
)

from knowledge_base import KNOWLEDGE_BASE


def retrieve_knowledge(
    question,
    database="sample",
    top_k=3
):

    documents = [
        document
        for document in KNOWLEDGE_BASE
        if document["database"] == database
    ]

    if not documents or not question.strip():

        return []

    texts = [
        document["topic"] + " " + document["content"]
        for document in documents
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    document_vectors = vectorizer.fit_transform(
        texts
    )

    question_vector = vectorizer.transform(
        [question]
    )

    scores = cosine_similarity(
        question_vector,
        document_vectors
    )[0]

    ranked_indices = scores.argsort()[::-1]

    retrieved = []

    for index in ranked_indices[:top_k]:

        if scores[index] > 0:

            retrieved.append({
                "topic": documents[index]["topic"],
                "content": documents[index]["content"],
                "score": float(scores[index])
            })

    return retrieved


def build_retrieved_context(
    question,
    database="sample"
):

    documents = retrieve_knowledge(
        question,
        database
    )

    if not documents:

        return "No relevant additional knowledge found."

    context = []

    for document in documents:

        context.append(
            f"Topic: {document['topic']}\n"
            f"{document['content']}"
        )

    return "\n\n".join(context)


if __name__ == "__main__":

    question = input("Enter your question: ")

    database = input("Enter database name: ")

    results = retrieve_knowledge(
        question,
        database
    )

    for result in results:

        print("\nTopic:", result["topic"])

        print(
            "Similarity:",
            round(result["score"], 4)
        )

        print(result["content"])
