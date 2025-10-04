# test_crud.py
from crud import S3Database

# Usa el bucket que ya creaste en AWS
BUCKET_NAME = "agenteinteligente"  # 👈 cámbialo por el tuyo real si es distinto

# Inicializamos la clase
db = S3Database(bucket_name=BUCKET_NAME)

print("=== TEST CHATS ===")
chat_id = db.create_chat("Mi primer chat")
print("✅ Chat creado:", chat_id)
print("📋 Chats actuales:", db.list_chats())

db.update_chat(chat_id, "Chat actualizado")
print("📋 Chats después de update:", db.list_chats())

db.delete_chat(chat_id)
print("📋 Chats después de delete:", db.list_chats())

print("\n=== TEST MESSAGES ===")
chat_id2 = db.create_chat("Chat con mensajes")
db.create_message(chat_id2, sender="user", content="Hola mundo")
db.create_message(chat_id2, sender="bot", content="Hola humano")

print("📩 Mensajes:", db.get_messages(chat_id2))
db.delete_messages(chat_id2)
print("📩 Mensajes después de delete:", db.get_messages(chat_id2))

print("\n=== TEST SOURCES ===")
source_id = db.create_source("doc1.txt", "Contenido inicial", type="text", chat_id=chat_id2)
print("✅ Source creado:", source_id)
print("📂 Sources actuales:", db.list_sources())

db.delete_source(source_id)
print("📂 Sources después de delete:", db.list_sources())
