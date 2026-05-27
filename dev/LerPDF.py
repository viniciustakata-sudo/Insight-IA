from PyPDF2 import PdfReader


class LeitorPDF:

    def __init__(self, caminho_arquivo: str):

        self.caminho_arquivo = caminho_arquivo

        self.reader = PdfReader(caminho_arquivo)

        self.texto_bruto = ""

    def extrair_texto(self) -> str:
        
        textos = []

        for pagina in self.reader.pages:

            texto = pagina.extract_text()

            if texto:

                textos.append(texto)

        self.texto_bruto = "\n".join(textos)

        return self.limpar_texto()

    def limpar_texto(self) -> str:

        texto_limpo = self.texto_bruto

        # Remove espaços duplicados
        texto_limpo = " ".join(texto_limpo.split())

        # Reorganiza quebras de linha
        texto_limpo = texto_limpo.replace(" \n ", "\n")

        self.texto_bruto = texto_limpo

        return self.texto_bruto

    def total_paginas(self) -> int:
        return len(self.reader.pages)