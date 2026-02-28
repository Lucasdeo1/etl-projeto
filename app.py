import streamlit as st
import pandas as pd
from src.etl import executar_etl
import os

st.title("📊 Sistema ETL - Cadastro de Clientes")

# Criar arquivo se não existir
if not os.path.exists("data/clientes.csv"):
    df_base = pd.DataFrame(columns=["Nome", "Conta", "Cartao", "Limite"])
    df_base.to_csv("data/clientes.csv", index=False)

st.header("Cadastrar Cliente")

nome = st.text_input("Nome")
conta = st.text_input("Conta")
cartao = st.text_input("Cartão")
limite = st.number_input("Limite", min_value=0)

if st.button("Salvar Cliente"):
    novo_cliente = pd.DataFrame([{
        "Nome": nome,
        "Conta": conta,
        "Cartao": cartao,
        "Limite": limite
    }])

    novo_cliente.to_csv("data/clientes.csv", mode="a", header=False, index=False)
    st.success("Cliente salvo com sucesso!")

st.divider()

st.header("Executar ETL")

if st.button("Rodar ETL"):
    df_tratado = executar_etl()
    st.success("ETL executado com sucesso!")
    st.dataframe(df_tratado)

    st.subheader("Distribuição de Perfis")
    st.bar_chart(df_tratado["Perfil"].value_counts())