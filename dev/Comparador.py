import pandas as pd


class ComparadorFinanceiro:

    def __init__(self, df1, df2):

        self.df1 = df1

        self.df2 = df2

    def comparar_resumo_financeiro(self):

        # Compara entradas, saídas e saldo entre dois meses.

        entradas1 = self.df1[
            self.df1["tipo"] == "credito"
        ]["valor"].sum()

        entradas2 = self.df2[
            self.df2["tipo"] == "credito"
        ]["valor"].sum()

        saidas1 = self.df1[
            self.df1["tipo"] == "debito"
        ]["valor"].sum()

        saidas2 = self.df2[
            self.df2["tipo"] == "debito"
        ]["valor"].sum()

        saldo1 = entradas1 + saidas1

        saldo2 = entradas2 + saidas2

        print("\nCOMPARAÇÃO FINANCEIRA:\n")

        print(f"Entradas Mês 1: R$ {entradas1:.2f}")
        print(f"Entradas Mês 2: R$ {entradas2:.2f}")

        print()

        print(f"Saídas Mês 1: R$ {abs(saidas1):.2f}")
        print(f"Saídas Mês 2: R$ {abs(saidas2):.2f}")

        print()

        print(f"Saldo Mês 1: R$ {saldo1:.2f}")
        print(f"Saldo Mês 2: R$ {saldo2:.2f}")

        diferenca = saldo2 - saldo1

        print()

        print(f"Variação Financeira: R$ {diferenca:.2f}")

    def comparar_categorias(self):

        cat1 = (
            self.df1.groupby("categoria")["valor"]
            .sum()
        )

        cat2 = (
            self.df2.groupby("categoria")["valor"]
            .sum()
        )

        comparacao = pd.DataFrame({
            "Mes_1": cat1,
            "Mes_2": cat2
        }).fillna(0)

        comparacao["Diferença"] = (
            comparacao["Mes_2"] -
            comparacao["Mes_1"]
        )

        print("\nCOMPARAÇÃO POR CATEGORIA:\n")

        print(comparacao)

    def maiores_diferencas(self):

        cat1 = (
            self.df1.groupby("categoria")["valor"]
            .sum()
        )

        cat2 = (
            self.df2.groupby("categoria")["valor"]
            .sum()
        )

        comparacao = pd.DataFrame({
            "Mes_1": cat1,
            "Mes_2": cat2
        }).fillna(0)

        comparacao["Diferença"] = (
            comparacao["Mes_2"] -
            comparacao["Mes_1"]
        )

        maiores = comparacao.sort_values(
            by="Diferença",
            ascending=False
        )

        print("\nMAIORES DIFERENÇAS:\n")

        print(maiores)