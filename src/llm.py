from llama_cpp import Llama

def trim_context(chunks, query, max_ctx=1024, max_output=120):
    context = ""

    for chunk in chunks:
        temp = context + chunk + "\n"

        prompt = f"""
[INST]
Logs:
{temp}

Question:
{query}
[/INST]
"""

        tokens = len(llm.tokenize(prompt.encode("utf-8")))

        if tokens + max_output > max_ctx:
            break

        context = temp

    return context
llm = Llama(
    model_path="../models/mistral-7b-instruct-v0.2.Q4_K_M.gguf",
    n_ctx=1024,
    n_threads=6,
    verbose=False
)


def generate_answer(query, context_chunks):
    context = trim_context(context_chunks, query)

    prompt = f"""
[INST]
You are an expert SRE assistant.

Analyze the logs carefully:
- Identify errors
- Detect patterns
- Explain root cause

Logs:
{context}

Question:
{query}
[/INST]
"""

    output = llm(
        prompt,
        max_tokens=120,
        temperature=0.3,
        stop=["</s>"]
    )

    return output["choices"][0]["text"].strip()