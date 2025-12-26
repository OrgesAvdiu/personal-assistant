from django.urls import path
from .views import ChatView, ConversationView

urlpatterns = [
    path('chat/', ChatView.as_view(), name='chat'),
    path('conversations/<uuid:pk>/', ConversationView.as_view(), name='conversation'),
]
