import json
import csv
from pathlib import Path
from chat.models import Conversation
from chatHorsLines.models import AnalyzedMessage
from datetime import datetime

EXPORT_PATH = Path("exports")  # dossier à la racine du projet
EXPORT_PATH.mkdir(exist_ok=True)

def export_conversations_to_json(filename="conversations.json"):
    data = []

    conversations = Conversation.objects.prefetch_related("messages").order_by("created_at")
    for conv in conversations:
        conv_data = {
            "id": conv.id,
            "identification": conv.identification.name,
            "created_at": conv.created_at.isoformat(),
            "messages": []
        }
        for msg in conv.messages.all().order_by("created_at"):
            conv_data["messages"].append({
                "role": msg.role,
                "content": msg.content,
                "created_at": msg.created_at.isoformat()
            })
        data.append(conv_data)

    filepath = EXPORT_PATH / filename
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"✅ Exporté {len(data)} conversations vers {filepath}")
    return filepath
def export_messages_to_csv(filename=None):
    if filename is None:
        filename = f"conversation-{datetime.now().strftime('%d-%m-%Y')}.csv"
        
    filepath = EXPORT_PATH / filename
    conversations = Conversation.objects.prefetch_related("messages").order_by("created_at")

    with open(filepath, "w", encoding="utf-8", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["conversation_id", "identification", "role", "content", "created_at"])

        for conv in conversations:
            for msg in conv.messages.all().order_by("created_at"):
                writer.writerow([
                    conv.id,
                    conv.identification.name,
                    msg.role,
                    msg.content,
                    msg.created_at.isoformat()
                ])

    print(f"✅ Exporté vers {filepath}")
    return filepath
def save_messages_for_analysis():
    conversations = Conversation.objects.prefetch_related("messages").all()
    for conv in conversations:
        for msg in conv.messages.all().order_by("created_at"):
            AnalyzedMessage.objects.create(
                conversation_id=conv.id,
                identification=conv.identification.name,
                role=msg.role,
                content=msg.content,
                created_at=msg.created_at,
            )
    print("✅ Sauvegardé tous les messages dans AnalyzedMessage")