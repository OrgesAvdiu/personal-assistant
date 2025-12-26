from typing import List
from django.shortcuts import get_object_or_404
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Conversation, Message, Document, Memory
from .serializers import ConversationSerializer
from .services.embedding_service import get_embedding
from .services.openai_chat import chat_with_context, extract_long_term_facts
from .services.vector_search import find_similar_documents


def build_history(conversation: Conversation, max_messages: int = 20) -> List[dict]:
	msgs = conversation.messages.order_by('-created_at')[:max_messages]
	return [{"role": m.role, "content": m.content} for m in reversed(list(msgs))]


class ChatView(APIView):
	def post(self, request):
		conversation_id = request.data.get('conversation_id')
		user_message = request.data.get('message')
		if not user_message:
			return Response({"error": "message is required"}, status=status.HTTP_400_BAD_REQUEST)

		if conversation_id:
			conversation = get_object_or_404(Conversation, pk=conversation_id)
		else:
			conversation = Conversation.objects.create()

		user_msg = Message.objects.create(conversation=conversation, role='user', content=user_message)
		user_emb = get_embedding(user_message)
		user_msg.embedding = user_emb
		user_msg.save()

		# Retrieve relevant docs and memories
		top_k = getattr(settings, 'TOP_K', 5)
		
		# Fetch all docs and memories with embeddings
		docs = Document.objects.filter(embedding__isnull=False).values_list('id', 'embedding', 'content')
		doc_snippets = find_similar_documents(user_emb, list(docs), top_k)
		
		mems = Memory.objects.filter(embedding__isnull=False).values_list('id', 'embedding', 'content')
		mem_snippets = find_similar_documents(user_emb, list(mems), top_k)
		
		context_snippets = doc_snippets + mem_snippets

		history = build_history(conversation)
		reply_text = chat_with_context(history + [{"role": "user", "content": user_message}], context_snippets)

		asst_msg = Message.objects.create(conversation=conversation, role='assistant', content=reply_text)
		asst_emb = get_embedding(reply_text)
		asst_msg.embedding = asst_emb
		asst_msg.save()

		# Extract potential long-term facts and store
		try:
			facts = extract_long_term_facts(reply_text)
			if facts:
				mem = Memory.objects.create(
					conversation=conversation,
					type='LONG_TERM',
					content=facts,
					importance=0.7,
				)
				mem.embedding = get_embedding(facts)
				mem.save()
		except Exception:
			pass

		return Response({
			"conversation_id": str(conversation.id),
			"reply": reply_text,
		})


class ConversationView(APIView):
	def get(self, request, pk):
		convo = get_object_or_404(Conversation, pk=pk)
		return Response(ConversationSerializer(convo).data)
