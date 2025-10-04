## codigo para crear las tablas en S3 como archivos vacíos
import pandas as pd
import boto3

s3 = boto3.client("s3")
bucket_name = "agenteinteligente"

# Definimos los esquemas vacíos
chat_df = pd.DataFrame(columns=["id", "title", "created_at", "updated_at"])
sources_df = pd.DataFrame(columns=["id", "name", "source_text", "type", "chat_id"])
messages_df = pd.DataFrame(columns=["id", "chat_id", "sender", "content", "timestamp"])

# Guardamos en formato Parquet (más eficiente que CSV)
chat_df.to_parquet("chat.parquet", index=False)
sources_df.to_parquet("sources.parquet", index=False)
messages_df.to_parquet("messages.parquet", index=False)

# Subimos a S3
s3.upload_file("chat.parquet", bucket_name, "tables/chat/chat.parquet")
s3.upload_file("sources.parquet", bucket_name, "tables/sources/sources.parquet")
s3.upload_file("messages.parquet", bucket_name, "tables/messages/messages.parquet")

print("✅ Tablas creadas en S3 como archivos vacíos")

