# chat/views.py
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json
from google import genai
from .models import Conversation, Message, IdentificationCateg
from rest_framework_simplejwt.authentication import JWTAuthentication

# Initialisation du client Google GenAI
client = genai.Client(api_key="AIzaSyD1ArdI0kAEw5Jv-K2_mMTvMp6WPt0UNgA")


@method_decorator(csrf_exempt, name='dispatch')
class ChatAPIView(View):
    """
    Classe pour gérer les interactions avec Gemini via une API.
    """

    def post(self, request):
        try:
            # Récupérer l'utilisateur à partir du token JWT
            jwt_authenticator = JWTAuthentication()
            user, _ = jwt_authenticator.authenticate(request)

            if not user:
                return JsonResponse({"error": "User not authenticated"}, status=401)

            data = json.loads(request.body)

            user_message = data.get("message", "").strip()
            conversation_id = data.get("conversation_id")  # si on veut continuer une conv

            if not user_message:
                return JsonResponse({"error": "The 'message' field is required"}, status=400)

            # 1. Récupérer l'identification à partir de l'utilisateur connecté
            identification, created = IdentificationCateg.objects.get_or_create(name=user.id)
            if created and data.get("title"):
                identification.title = data["title"]
                identification.save()

            # 2. Créer ou récupérer une conversation
            if conversation_id:
                conversation = Conversation.objects.filter(id=conversation_id, identification=identification).first()
                if not conversation:
                    return JsonResponse({"error": "Conversation not found"}, status=404)
            else:
                # Créer une nouvelle conversation si aucun ID n'est fourni
                conversation = Conversation.objects.create(identification=identification)

            # 3. Sauvegarder le message utilisateur
            Message.objects.create(conversation=conversation, role="user", content=user_message)

            # 4. Récupérer l'historique des messages pour la conversation
            messages = Message.objects.filter(conversation=conversation).order_by("created_at")
            history = "\n".join([f"{msg.role}: {msg.content}" for msg in messages])

            # 5. Appeler Gemini avec l'historique complet
            full_prompt = f"Conversation history:\n{history}\n\nUser: {user_message}\nAssistant:"
            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents=full_prompt
            )

            ai_reply = response.text

            # 6. Sauvegarder la réponse
            Message.objects.create(conversation=conversation, role="assistant", content=ai_reply)

            return JsonResponse({
                "conversation_id": conversation.id,
                "reply": ai_reply
            })

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
