from typing import List, Dict
from openai import OpenAI
from django.conf import settings

SYSTEM_PROMPT = (
    "You are Orges Avdiu's personal AI assistant."
    " You are trained on Orges's professional CV and documents."
    " Be accurate, concise, and helpful."
    " When asked about Orges, reference relevant facts from retrieved context."
)


def chat_with_context(history: List[Dict], context_snippets: List[str]) -> str:
    model = getattr(settings, 'CHAT_MODEL', 'gpt-4o')
    context_block = "\n\n".join([f"- {s}" for s in context_snippets])
    system = SYSTEM_PROMPT + (f"\nRelevant context:\n{context_block}" if context_snippets else "")
    messages = [{"role": "system", "content": system}] + history
    client = OpenAI(api_key=getattr(settings, 'OPENAI_API_KEY', ''))
    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.2,
    )
    return resp.choices[0].message.content


def extract_long_term_facts(reply_text: str) -> str:
    """Ask the model to summarize durable facts suitable for long-term memory."""
    model = getattr(settings, 'CHAT_MODEL', 'gpt-4o')
    prompt = (
        "From the assistant reply, extract 3-5 concise, durable facts about Orges"
        " that would be useful as long-term memory."
        " Return bullet points only, no extra commentary."
    )
    client = OpenAI(api_key=getattr(settings, 'OPENAI_API_KEY', ''))
    resp = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You summarize facts succinctly."},
            {"role": "user", "content": prompt + "\n\nReply:\n" + reply_text},
        ],
        temperature=0.2,
    )
    return resp.choices[0].message.content
