import json
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings


def load_data():
    with open("data/knowledge.json") as f:
        data = json.load(f)

    texts = []

    for plan in data["pricing"]:
        texts.append(
            f"{plan['plan']} plan costs {plan['price']} with features {', '.join(plan['features'])}"
        )

    for policy in data["policies"]:
        texts.append(policy)

    return texts


def create_vectorstore():
    texts = load_data()

    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.from_texts(texts, embeddings)
    return vectorstore


def retrieve(query, vectorstore):
    results = vectorstore.similarity_search(query, k=2)
    return [r.page_content for r in results]