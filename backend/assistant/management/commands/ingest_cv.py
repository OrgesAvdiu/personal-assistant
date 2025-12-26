import os
from django.core.management.base import BaseCommand
from django.conf import settings

from assistant.models import Document
from assistant.services.embedding_service import get_embedding

DATA_PATH = os.path.join(settings.BASE_DIR, '..', 'data', 'cv.txt')


class Command(BaseCommand):
    help = 'Ingest CV text into Documents with embeddings.'

    def handle(self, *args, **options):
        path = os.path.abspath(DATA_PATH)
        if not os.path.exists(path):
            self.stderr.write(self.style.ERROR(f"CV file not found: {path}"))
            return
        with open(path, 'r', encoding='utf-8') as f:
            text = f.read()
        chunks = self.chunk_text(text)
        for i, chunk in enumerate(chunks):
            title = f"CV Chunk {i+1}"
            emb = get_embedding(chunk)
            Document.objects.create(title=title, content=chunk, embedding=emb, metadata={"source": "cv"})
        self.stdout.write(self.style.SUCCESS(f"Ingested {len(chunks)} CV chunks."))

    def chunk_text(self, text: str):
        # Simple chunking by paragraphs; improve as needed
        paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
        chunks = []
        current = ''
        for p in paragraphs:
            if len(current) + len(p) < 1500:
                current = (current + '\n\n' + p) if current else p
            else:
                chunks.append(current)
                current = p
        if current:
            chunks.append(current)
        return chunks
