import pandas as pd

def executar_etl():
    df = pd.read_csv("data/clientes.csv")
    df.columns = df.columns.str.strip()

    print("Colunas encontradas:", df.columns)  # 👈 aqui dentro

    if "Limite" not in df.columns:
        raise ValueError("Coluna 'Limite' não encontrada no CSV")

    def classificar_cliente(limite):
        if limite >= 7000:
            return "Alta Renda"
        elif limite >= 4000:
            return "Média Renda"
        else:
            return "Baixa Renda"

    df["Perfil"] = df["Limite"].apply(classificar_cliente)

    df.to_csv("data/clientes_tratados.csv", index=False)

    return df