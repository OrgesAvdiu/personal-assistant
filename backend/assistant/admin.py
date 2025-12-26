from django.contrib import admin
from .models import Conversation, Message, Document, Memory


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at')
    search_fields = ('title',)
    ordering = ('-created_at',)


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'conversation', 'role', 'content_preview', 'created_at')
    search_fields = ('content', 'conversation__title')
    list_filter = ('role', 'created_at')
    ordering = ('-created_at',)
    readonly_fields = ('embedding', 'created_at')
    
    def content_preview(self, obj):
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    content_preview.short_description = 'Content'


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at')
    search_fields = ('title', 'content')
    ordering = ('-created_at',)
    readonly_fields = ('embedding', 'created_at')


@admin.register(Memory)
class MemoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'type', 'importance', 'content_preview', 'created_at')
    search_fields = ('content',)
    list_filter = ('type', 'importance', 'created_at')
    ordering = ('-created_at',)
    readonly_fields = ('embedding', 'created_at')
    
    def content_preview(self, obj):
        return obj.content[:50] + '...' if len(obj.content) > 50 else obj.content
    content_preview.short_description = 'Content'
