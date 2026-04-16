from log_loader import fetch_macos_logs
from preprocess import filter_logs, chunk_logs
from rag import build_index, retrieve
from llm import generate_answer
from utils import print_section


def main():
    print("🚀 AI Log Analyzer (Standalone)\n")

    # Load logs
    logs = fetch_macos_logs("1m")

    # Filter
    filtered = filter_logs(logs)

    if not filtered.strip():
        print("✅ No critical logs found.")
        return

    # Chunk
    chunks = chunk_logs(filtered)

    # Build FAISS
    index = build_index(chunks)

    while True:
        query = input("\nAsk (exit to quit): ")

        if query == "exit":
            break

        context = retrieve(query, index, chunks)
        answer = generate_answer(query, context)

        print_section("Relevant Logs")
        print("\n\n".join(context))

        print_section("AI Answer")
        print(answer)


if __name__ == "__main__":
    main()