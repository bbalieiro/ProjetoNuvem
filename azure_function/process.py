import pandas as pd
from io import BytesIO
from azure.storage.blob import BlobServiceClient
import os


AZURE_CONNECTION_STRING = os.getenv("AzureWebJobsStorage")
OUTPUT_CONTAINER = "dados-processados"
OUTPUT_BLOB = "resultado.csv"


client = BlobServiceClient.from_connection_string(AZURE_CONNECTION_STRING)


def process_data(raw_bytes):
df = pd.read_csv(BytesIO(raw_bytes))


# Exemplo simples de processamento
df['total'] = df.select_dtypes(include=['number']).sum(axis=1)


output = df.to_csv(index=False).encode("utf-8")


container = client.get_container_client(OUTPUT_CONTAINER)
container.upload_blob(OUTPUT_BLOB, output, overwrite=True)