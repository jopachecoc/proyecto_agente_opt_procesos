
import boto3
import pandas as pd
from io import BytesIO


class S3Database:
    def __init__(self, bucket_name, chats_key="tables/chats.parquet", 
                 sources_key="tables/sources.parquet", 
                 messages_key="tables/messages.parquet"):
        self.s3 = boto3.client("s3")
        self.bucket = bucket_name
        self.chats_key = chats_key
        self.sources_key = sources_key
        self.messages_key = messages_key

    # --- Helpers internos ---
    def _read_parquet(self, key):
        try:
            response = self.s3.get_object(Bucket=self.bucket, Key=key)
            return pd.read_parquet(BytesIO(response["Body"].read()))
        except self.s3.exceptions.NoSuchKey:
            return pd.DataFrame()  # vacío si no existe

    def _write_parquet(self, df, key):
        out_buffer = BytesIO()
        df.to_parquet(out_buffer, index=False)
        self.s3.put_object(Bucket=self.bucket, Key=key, Body=out_buffer.getvalue())

    # --- CRUD Chats ---
    def create_chat(self, title):
        chats = self._read_parquet(self.chats_key)
        new_id = (chats["id"].max() + 1) if not chats.empty else 1
        new_row = pd.DataFrame([{"id": new_id, "title": title}])
        chats = pd.concat([chats, new_row], ignore_index=True)
        self._write_parquet(chats, self.chats_key)
        return new_id

    def list_chats(self):
        return self._read_parquet(self.chats_key).to_dict(orient="records")

    def update_chat(self, chat_id, new_title):
        chats = self._read_parquet(self.chats_key)
        chats.loc[chats["id"] == chat_id, "title"] = new_title
        self._write_parquet(chats, self.chats_key)

    def delete_chat(self, chat_id):
        chats = self._read_parquet(self.chats_key)
        chats = chats[chats["id"] != chat_id]
        self._write_parquet(chats, self.chats_key)

    # --- CRUD Messages ---
    def create_message(self, chat_id, sender, content):
        msgs = self._read_parquet(self.messages_key)
        new_id = (msgs["id"].max() + 1) if not msgs.empty else 1
        new_row = pd.DataFrame([{
            "id": new_id,
            "chat_id": chat_id,
            "sender": sender,
            "content": content
        }])
        msgs = pd.concat([msgs, new_row], ignore_index=True)
        self._write_parquet(msgs, self.messages_key)

    def get_messages(self, chat_id):
        msgs = self._read_parquet(self.messages_key)
        return msgs[msgs["chat_id"] == chat_id].to_dict(orient="records")

    def delete_messages(self, chat_id):
        msgs = self._read_parquet(self.messages_key)
        msgs = msgs[msgs["chat_id"] != chat_id]
        self._write_parquet(msgs, self.messages_key)

    # --- CRUD Sources ---
    def create_source(self, name, source_text, type="document", chat_id=None):
        sources = self._read_parquet(self.sources_key)
        new_id = (sources["id"].max() + 1) if not sources.empty else 1
        new_row = pd.DataFrame([{
            "id": new_id,
            "name": name,
            "source_text": source_text,
            "type": type,
            "chat_id": chat_id
        }])
        sources = pd.concat([sources, new_row], ignore_index=True)
        self._write_parquet(sources, self.sources_key)
        return new_id

    def list_sources(self):
        return self._read_parquet(self.sources_key).to_dict(orient="records")

    def delete_source(self, source_id):
        sources = self._read_parquet(self.sources_key)
        sources = sources[sources["id"] != source_id]
        self._write_parquet(sources, self.sources_key)


print("ℹ️ Clase S3Database definida con éxito 🚀")
