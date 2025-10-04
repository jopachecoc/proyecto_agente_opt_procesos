
from file_validator import FileValidator



db = S3Database(bucket_name="agenteinteligente")

# Crear un source
src_id = db.create_source(name="manual.pdf", source_text="Contenido inicial", chat_id=1)
print("Nuevo source:", src_id)

# Listar sources
print(db.list_sources())

# Actualizar source
db.update_source(src_id, new_text="Contenido actualizado", new_name="manual_v2.pdf")

# Eliminar source
db.delete_source(src_id)
