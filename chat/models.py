# chat/models.py
from django.db import models

class IdentificationCateg(models.Model):
    """
    Catégorie ou identifiant pour relier les conversations.
    Exemple: un user_id, un projet, un groupe d'expérimentation, etc.
    """
    name = models.CharField(max_length=255, unique=True)
    title = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.name


class Conversation(models.Model):
    """
    Une conversation regroupe plusieurs messages échangés avec Gemini.
    """
    identification = models.ForeignKey(
        IdentificationCateg,
        on_delete=models.CASCADE,
        related_name="conversations"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Conversation {self.id} ({self.identification.name})"


class Message(models.Model):
    """
    Un message peut venir de l'utilisateur ou de l'IA.
    """
    ROLE_CHOICES = (
        ("user", "Utilisateur"),
        ("assistant", "Assistant"),
    )

    conversation = models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
        related_name="messages"
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.role}: {self.content[:30]}..."
