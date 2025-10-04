#import pandas as pd
#import boto3
#import pyarrow as pa
#import pyarrow.parquet as pq
#from io import BytesIO
#import datetime
#
## Simulación de datos diarios
#data = {
#    "fecha": [datetime.date.today()],
#    "actividad": ["Proceso X"],
#    "descripcion": ["Optimización de flujo"],
#    "costo": [120.5],
#    "tiempo": [3.4]
#}
#
#df = pd.DataFrame(data)
#
## Configuración AWS
#aws_access_key = "TU_ACCESS_KEY"
#aws_secret_key = "TU_SECRET_KEY"
#bucket_name = "mi-bucket-procesos"
#region_name = "us-east-1"
#
#s3 = boto3.client(
#    "s3",
#    aws_access_key_id=aws_access_key,
#    aws_secret_access_key=aws_secret_key,
#    region_name=region_name
#)
#
## Convertir DataFrame a Parquet en memoria
#buffer = BytesIO()
#df.to_parquet(buffer, engine="pyarrow", index=False)
#
## Nombre del archivo en función de la fecha
#file_name = f"registros/fecha={datetime.date.today()}/data.parquet"
#
## Subir a S3
#s3.put_object(Bucket=bucket_name, Key=file_name, Body=buffer.getvalue())
#
#print(f"✅ Guardado en s3://{bucket_name}/{file_name}")
#