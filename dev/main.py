from AnalisadorExtrato import AnalisadorExtrato
from ClassePandas import AnalisePandas


def main():

    caminho_arquivo = r"C:\Users\Vinic\OneDrive\Desktop\Faculdade\Ia na Pratica\dev\Notas\Extrato1.pdf"

    analisador = AnalisadorExtrato(caminho_arquivo)

    resultado = analisador.analisar()

    analise = AnalisePandas(resultado)

    analise.mostrar_dataframe()

    analise.total_por_categoria()

    analise.maiores_despesas()

    analise.resumo_financeiro()


if __name__ == "__main__":
    main()