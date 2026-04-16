def filter_logs(logs):
    keywords = ["error", "fail", "panic", "critical", "crash"]

    filtered = []
    for line in logs.split("\n"):
        if any(k in line.lower() for k in keywords):
            filtered.append(line)

    return "\n".join(filtered)


def chunk_logs(logs, chunk_size=20):
    lines = logs.split("\n")
    chunks = []

    for i in range(0, len(lines), chunk_size):
        chunk = "\n".join(lines[i:i+chunk_size])
        chunks.append(chunk)

    return chunks