import boto3
import pandas as pd
from botocore.exceptions import ClientError

# Configuración
bucket_name = "agenteinteligente"
key = "tables/chat/chat.parquet"
#
## Conectar con S3
s3 = boto3.client("s3")


# Definimos los esquemas vacíos
schemas = {
    "tables/chat/chat.parquet": pd.DataFrame(columns=["id", "title", "created_at", "updated_at"]),
    "tables/sources/sources.parquet": pd.DataFrame(columns=["id", "name", "source_text", "type", "chat_id"]),
    "tables/messages/messages.parquet": pd.DataFrame(columns=["id", "chat_id", "sender", "content", "timestamp"]),
}

def file_exists(bucket, key):
    """Verifica si un archivo existe en S3"""
    try:
        s3.head_object(Bucket=bucket, Key=key)
        return True
    except ClientError as e:
        if e.response["Error"]["Code"] == "404":
            return False
        else:
            raise  # Otro error real

# Recorremos cada tabla
for key, df in schemas.items():
    if not file_exists(bucket_name, key):
        local_file = key.split("/")[-1]  # nombre simple del archivo
        df.to_parquet(local_file, index=False)  # crear archivo vacío
        s3.upload_file(local_file, bucket_name, key)  # subir a S3
        print(f"✅ {key} creado en S3")
    else:
        print(f"ℹ️ {key} ya existe en S3, no se modificó.")

