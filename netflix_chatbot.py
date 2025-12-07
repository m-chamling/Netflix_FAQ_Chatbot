import os
import sys
import warnings
import contextlib

os.environ["TOKENIZERS_PARALLELISM"] = "false"
warnings.filterwarnings("ignore")


@contextlib.contextmanager
def hide_stderr():
    original = sys.stderr
    sys.stderr = open(os.devnull, "w")
    try:
        yield
    finally:
        sys.stderr = original


with hide_stderr():
    import pandas as pd
    from dotenv import load_dotenv
    from langchain_community.vectorstores import Chroma
    from langchain_community.embeddings import HuggingFaceEmbeddings
    from langchain.chains import RetrievalQA
    from langchain.schema import Document
    from langchain_groq import ChatGroq


def main():
    load_dotenv()
    groq_key = os.getenv("GROQ_API_KEY")
    if not groq_key:
        print("ERROR: GROQ_API_KEY missing in .env")
        sys.exit(1)

    csv_path = "netflix_faq_dataset.csv"
    if not os.path.exists(csv_path):
        print(f"ERROR: '{csv_path}' not found")
        sys.exit(1)

    df = pd.read_csv(csv_path)
    df.columns = [c.strip().lower() for c in df.columns]

    if "question" not in df.columns or "answer" not in df.columns:
        print("ERROR: CSV must have 'question' and 'answer' columns")
        sys.exit(1)

    docs = []
    for _, row in df.iterrows():
        text = f"Question: {row['question']}\nAnswer: {row['answer']}"
        docs.append(Document(page_content=text))

    print("Building embeddings and vector store...")

    with hide_stderr():
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        vectorstore = Chroma.from_documents(
            docs,
            embedding=embeddings,
            collection_name="netflix_faq_collection",
        )

    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.2,
    )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=False,
    )

    print("\n Netflix FAQ Chatbot is ready!")
    print('Ask a question, or type "exit" to quit.\n')

    while True:
        q = input("You: ").strip()
        if q.lower() in ["exit", "quit"]:
            print("Bot: Goodbye!")
            break
        if not q:
            continue

        with hide_stderr():
            result = qa_chain({"query": q})

        print(f"Bot: {result['result']}\n")


if __name__ == "__main__":
    main()
