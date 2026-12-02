from sentence_transformers import CrossEncoder

reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

def rerank_documents(question, docs, top_k= 3):

    pairs = [
        (
            question,
            doc.page_content
        )
        for doc in docs
    ]

    scores = reranker.predict(
        pairs
    )

    scored_docs = list(
        zip(
            docs,
            scores
        )
    )

    scored_docs.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return [
        doc for doc, score in scored_docs[:top_k]
    ]
