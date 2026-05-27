import pandas as pd


class AnalisePandas:

    def __init__(self, dados_json: dict):

        self.dados_json = dados_json

        self.df = pd.DataFrame(
            self.dados_json["transacoes"]
        )

        self.tratar_dados()

    def tratar_dados(self):
        # Remove duplicatas
        self.df = self.df.drop_duplicates()

        # Remove valores nulos
        self.df = self.df.dropna()

        # Converte valores para float
        self.df["valor"] = self.df["valor"].astype(float)

        # Normaliza a coluna tipo
        self.df["tipo"] = (
            self.df["tipo"]
            .astype(str)
            .str.lower()
            .str.strip()
        )

        # Padroniza nomes
        self.df["tipo"] = self.df["tipo"].replace({
            "débito": "debito",
            "crédito": "credito",
            "saida": "debito",
            "entrada": "credito"
        })

    def mostrar_dataframe(self):
        print("\nDATAFRAME DAS TRANSAÇÕES:\n")

        print(self.df)

        print("\nTIPOS ENCONTRADOS:\n")

        print(self.df["tipo"].unique())

    def total_por_categoria(self):
        print("\nTOTAL POR CATEGORIA:\n")
        
        # Agrupa por categoria
        resultado = (
            self.df.groupby("categoria")["valor"]
            .sum()
            .sort_values(ascending=False)
        )

        print(resultado)

    def maiores_despesas(self):
        print("\nMAIORES DESPESAS:\n")

        # Maiores Despesas
        despesas = self.df[
            self.df["tipo"] == "debito"
        ]

        maiores = despesas.sort_values(
            by="valor",
            ascending=True
        ).head(3)

        print(maiores)

    def gastos_recorrentes(self):

        print("\nGASTOS RECORRENTES:\n")

        recorrentes = (
            self.df[
                self.df["tipo"] == "debito"
            ]
            .groupby("descricao")
            .agg({
                "valor": ["count", "sum", "mean"]
            })
        )

        recorrentes.columns = [
            "quantidade",
            "total_gasto",
            "media"
        ]

        recorrentes = recorrentes[
            recorrentes["quantidade"] > 1
        ]

        print(recorrentes)

    def resumo_financeiro(self):

        total_entradas = self.df[
            self.df["tipo"] == "credito"
        ]["valor"].sum()

        total_saidas = self.df[
            self.df["tipo"] == "debito"
        ]["valor"].sum()

        saldo = total_entradas + total_saidas

        print("\nRESUMO FINANCEIRO:\n")

        print(f"Total de entradas: R$ {total_entradas:.2f}")

        print(f"Total de saídas: R$ {(total_saidas):.2f}")

        print(f"Saldo final calculado: R$ {saldo:.2f}")