import streamlit as st
import pandas as pd
from utils.azure_blob import download_blob_as_csv


st.title("Dashboard de Análise - Azure Blob + Streamlit")


container = "dados-processados"
blob_name = "resultado.csv"


st.write("Buscando dados processados...")


df = download_blob_as_csv(container, blob_name)


if df is not None:
st.dataframe(df)
st.bar_chart(df.select_dtypes(include=['float', 'int']))
else:
st.error("Nenhum dado encontrado no Blob Storage.")