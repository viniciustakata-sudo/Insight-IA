import streamlit as st

from AnalisadorExtrato import AnalisadorExtrato
from ClassePandas import AnalisePandas
from Comparador import ComparadorFinanceiro


st.set_page_config(
    page_title="Analisador Financeiro IA",
    layout="wide"
)

st.title("Projeto Insight IA")

st.write(
    "Faça upload de dois extratos bancários em PDF."
)

arquivo1 = st.file_uploader(
    "Extrato Mês 1",
    type=["pdf"]
)

arquivo2 = st.file_uploader(
    "Extrato Mês 2",
    type=["pdf"]
)

if arquivo1 is not None and arquivo2 is not None:

    with open("temp1.pdf", "wb") as f:
        f.write(arquivo1.read())

    with open("temp2.pdf", "wb") as f:
        f.write(arquivo2.read())

    st.success("PDFs enviados com sucesso!")

    if st.button("Analisar Extratos"):

        with st.spinner("Analisando extratos..."):

            # Extrato 1

            analisador1 = AnalisadorExtrato("temp1.pdf")

            resultado1 = analisador1.analisar()

            analise1 = AnalisePandas(resultado1)

            df1 = analise1.df

            # Extrato 2

            analisador2 = AnalisadorExtrato("temp2.pdf")

            resultado2 = analisador2.analisar()

            analise2 = AnalisePandas(resultado2)

            df2 = analise2.df

            # Comparação

            comparador = ComparadorFinanceiro(
                df1,
                df2
            )

        st.success("Análise concluída!")


        # Dataframes  

        st.subheader("📋 Transações - Mês 1")

        st.dataframe(df1)

        st.subheader("📋 Transações - Mês 2")

        st.dataframe(df2)

        
        # Resumo Financeiro
        st.subheader("Resumo Financeiro")

        entradas1 = df1[
            df1["tipo"] == "credito"
        ]["valor"].sum()

        saidas1 = df1[
            df1["tipo"] == "debito"
        ]["valor"].sum()

        saldo1 = entradas1 + saidas1

        entradas2 = df2[
            df2["tipo"] == "credito"
        ]["valor"].sum()

        saidas2 = df2[
            df2["tipo"] == "debito"
        ]["valor"].sum()

        saldo2 = entradas2 + saidas2

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("## Mês 1")

            st.metric(
                "Entradas",
                f"R$ {entradas1:.2f}"
            )

            st.metric(
                "Saídas",
                f"R$ {(saidas1):.2f}"
            )

            st.metric(
                "Saldo",
                f"R$ {saldo1:.2f}"
            )

        with col2:

            st.markdown("## Mês 2")

            st.metric(
                "Entradas",
                f"R$ {entradas2:.2f}"
            )

            st.metric(
                "Saídas",
                f"R$ {(saidas2):.2f}"
            )

            st.metric(
                "Saldo",
                f"R$ {saldo2:.2f}"
            )


        # Gráficos
        st.subheader("📈 Comparação por Categoria")

        categoria1 = (
            df1.groupby("categoria")["valor"]
            .sum()
        )

        categoria2 = (
            df2.groupby("categoria")["valor"]
            .sum()
        )

        st.write("### Mês 1")

        st.bar_chart(categoria1)

        st.write("### Mês 2")

        st.bar_chart(categoria2)


        # Maiores Despesas
        st.subheader("Maiores Despesas")

        maiores1 = df1[
            df1["tipo"] == "debito"
        ].sort_values(
            by="valor"
        ).head(3)

        maiores2 = df2[
            df2["tipo"] == "debito"
        ].sort_values(
            by="valor"
        ).head(3)

        col3, col4 = st.columns(2)

        with col3:

            st.write("### Mês 1")

            st.dataframe(maiores1)

        with col4:

            st.write("### Mês 2")

            st.dataframe(maiores2)


        # Gastos Recorrentes
        st.subheader("Gastos Recorrentes")

        recorrentes1 = (
            df1[
                df1["tipo"] == "debito"
            ]
            .groupby("descricao")
            .agg({
                "valor": ["count", "sum", "mean"]
            })
        )

        recorrentes1.columns = [
            "quantidade",
            "total_gasto",
            "media"
        ]

        recorrentes1 = recorrentes1[
            recorrentes1["quantidade"] > 1
        ]

        st.dataframe(recorrentes1)