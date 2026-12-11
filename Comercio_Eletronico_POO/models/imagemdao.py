from pathlib import Path


class ImagemDAO:
    """Guarda as imagens dos produtos na pasta `imagens/` do projeto.

    Não herda de DAO porque o armazenamento aqui são arquivos de imagem,
    não um JSON de objetos. No JSON do produto fica apenas o nome do arquivo.
    """
    pasta = Path(__file__).resolve().parent.parent / "imagens"
    extensoes = (".png", ".jpg", ".jpeg", ".gif", ".webp")
    tamanho_maximo = 5 * 1024 * 1024  # 5 MB

    @classmethod
    def validar(cls, nome_arquivo, conteudo):
        extensao = Path(nome_arquivo).suffix.lower()
        if extensao not in cls.extensoes:
            raise ValueError("Formato de imagem não aceito. Use PNG, JPG, GIF ou WEBP.")
        if not conteudo:
            raise ValueError("O arquivo de imagem está vazio.")
        if len(conteudo) > cls.tamanho_maximo:
            raise ValueError("A imagem é grande demais. O limite é de 5 MB.")
        if not cls.__parece_imagem(conteudo):
            raise ValueError("O arquivo enviado não é uma imagem válida.")

    @classmethod
    def salvar(cls, nome_base, nome_arquivo, conteudo):
        """Grava a imagem como <nome_base>.<extensão> e devolve o nome do arquivo."""
        cls.validar(nome_arquivo, conteudo)
        cls.pasta.mkdir(exist_ok=True)
        nome = nome_base + Path(nome_arquivo).suffix.lower()
        (cls.pasta / nome).write_bytes(conteudo)
        return nome

    @classmethod
    def caminho(cls, nome):
        """Caminho do arquivo, ou None se o produto não tem imagem (ou o arquivo sumiu)."""
        if not nome:
            return None
        arquivo = cls.pasta / nome
        return arquivo if arquivo.is_file() else None

    @classmethod
    def excluir(cls, nome):
        arquivo = cls.caminho(nome)
        if arquivo:
            arquivo.unlink()

    @staticmethod
    def __parece_imagem(conteudo):
        # Confere os primeiros bytes ("assinatura") do arquivo, não só a extensão.
        return (conteudo.startswith(b"\x89PNG")
                or conteudo.startswith(b"\xff\xd8")
                or conteudo.startswith(b"GIF8")
                or (conteudo.startswith(b"RIFF") and conteudo[8:12] == b"WEBP"))
