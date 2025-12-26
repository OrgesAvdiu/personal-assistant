from typing import List
from openai import OpenAI
from django.conf import settings


def get_embedding(text: str) -> List[float]:
    model = getattr(settings, 'EMBEDDING_MODEL', 'text-embedding-3-large')
    text = text.replace("\n", " ")
    client = OpenAI(api_key=getattr(settings, 'OPENAI_API_KEY', ''))
    res = client.embeddings.create(model=model, input=text)
    return res.data[0].embedding
