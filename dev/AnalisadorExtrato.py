import json

from dotenv import load_dotenv
from openai import OpenAI

from LerPDF import LeitorPDF

load_dotenv()

cliente_ia = OpenAI()


class AnalisadorExtrato:

    def __init__(self, caminho_arquivo: str):

        leitor = LeitorPDF(caminho_arquivo)

        self.texto_bruto = leitor.extrair_texto()

        self.dados = {}

    def analisar(self) -> dict:

        resposta = cliente_ia.chat.completions.create(

            model="gpt-4o-mini",

            temperature=0,

            messages=[
                {
                    "role": "system",

                    "content": """
                    Você é um assistente financeiro especializado em análise de extratos bancários.

                    Sua tarefa é extrair as informações do extrato bancário
                    e retornar APENAS um JSON válido.

                    Estrutura esperada:

                    {
                        "titular": "",
                        "banco": "",
                        "periodo": "",
                        "saldo_inicial": 0,
                        "saldo_final": 0,
                        "total_entradas": 0,
                        "total_saidas": 0,

                        "transacoes": [
                            {
                                "data": "",
                                "descricao": "",
                                "valor": 0,
                                "tipo": "",
                                "categoria": ""
                            }
                        ],

                        "maiores_despesas": []
                    }

                    Categorias possíveis:
                    - Alimentação
                    - Transporte
                    - Mercado
                    - Saúde
                    - Lazer
                    - Salário
                    - Transferência
                    - Outros

                    Regras IMPORTANTES:

                    - Retorne apenas JSON
                    - Não use markdown
                    - Não explique nada
                    - Valores monetários devem ser números
                    - O campo "tipo" deve ser SOMENTE:
                      "credito" ou "debito"
                    - Valores de crédito devem ser positivos
                    - Valores de débito devem ser negativos
                    """
                },

                {
                    "role": "user",

                    "content": f"""
                    Aqui está o extrato bancário:

                    {self.texto_bruto}
                    """
                }
            ]
        )

        conteudo = resposta.choices[0].message.content

        try:

            self.dados = json.loads(conteudo)

            return self.dados

        except json.JSONDecodeError:

            print("\nERRO AO CONVERTER JSON\n")

            print(conteudo)

            return {}


if __name__ == "__main__":

    caminho_arquivo = (
        r"C:\Users\Vinic\OneDrive\Desktop\Faculdade\Ia na Pratica\dev\Notas\Extrato1.pdf"
    )

    analisador = AnalisadorExtrato(caminho_arquivo)

    resultado = analisador.analisar()

    print(resultado)