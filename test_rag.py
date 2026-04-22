from rag.rag_pipeline import create_vectorstore, retrieve

vs = create_vectorstore()

query = "What is the price of Pro plan?"
docs = retrieve(query, vs)

print(docs)