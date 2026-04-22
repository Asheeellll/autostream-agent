from rag.rag_pipeline import create_vectorstore, retrieve
from utils.intent import detect_intent
from utils.lead import capture_lead

# initialize once
vectorstore = create_vectorstore()


def run_agent():
    print("AI Agent Ready (type 'exit' to quit)\n")

    while True:
        query = input("User: ")

        if query.lower() == "exit":
            break

        intent = detect_intent(query)

        # HIGH INTENT → capture lead
        if intent == "high_intent":
            print("Agent: You seem interested! Let’s get your details.")

            name = input("Enter your name: ")
            email = input("Enter your email: ")

            response = capture_lead(name, email)
            print("Agent:", response)

        else:
            # use RAG
            docs = retrieve(query, vectorstore)

            print("Agent:")
            for d in docs:
                print("-", d)


if __name__ == "__main__":
    run_agent()