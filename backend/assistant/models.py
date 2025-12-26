from django.db import models
from django.conf import settings
import uuid


class Conversation(models.Model):
	id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
	title = models.CharField(max_length=255, blank=True, null=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self) -> str:
		return self.title or str(self.id)


class Message(models.Model):
	ROLE_CHOICES = (
		('user', 'User'),
		('assistant', 'Assistant'),
	)

	conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
	role = models.CharField(max_length=16, choices=ROLE_CHOICES)
	content = models.TextField()
	embedding = models.JSONField(blank=True, null=True)  # List of floats
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['created_at']


class Document(models.Model):
	title = models.CharField(max_length=255)
	content = models.TextField()
	embedding = models.JSONField(blank=True, null=True)  # List of floats
	metadata = models.JSONField(blank=True, null=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self) -> str:
		return self.title


class Memory(models.Model):
	TYPE_CHOICES = (
		('SHORT_TERM', 'Short Term'),
		('LONG_TERM', 'Long Term'),
	)

	conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='memories', blank=True, null=True)
	type = models.CharField(max_length=16, choices=TYPE_CHOICES)
	content = models.TextField()
	importance = models.FloatField(default=0.5)
	embedding = models.JSONField(blank=True, null=True)  # List of floats
	created_at = models.DateTimeField(auto_now_add=True)

	class Meta:
		indexes = [
			models.Index(fields=['type']),
		]

# Create your models here.
