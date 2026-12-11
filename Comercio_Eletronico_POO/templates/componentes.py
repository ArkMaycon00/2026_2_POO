import streamlit as st
from service import Service


class Componentes:
    """Pedaços de tela usados por várias páginas."""

    @staticmethod
    def executar(acao, mensagem_sucesso):
        """Roda uma ação do Service. Se der certo, avisa e recarrega a página;
        se uma regra de negócio falhar, mostra o motivo ao usuário."""
        try:
            acao()
        except (ValueError, TypeError) as erro:
            st.error(str(erro))
        else:
            st.toast(mensagem_sucesso, icon="✅")
            st.rerun()

    @staticmethod
    def imagem_produto(produto, largura=110):
        caminho = Service.produto_caminho_imagem(produto)
        if caminho:
            st.image(str(caminho), width=largura)
        else:
            st.caption("🖼️ Sem imagem")

    @staticmethod
    def estrelas(media, quantidade):
        if quantidade == 0:
            return "Sem avaliações"
        plural = "avaliação" if quantidade == 1 else "avaliações"
        return f"{'⭐' * round(media)} {media:.1f} ({quantidade} {plural})"

    @staticmethod
    def itens_do_pedido(id_venda):
        """Lista os itens de um pedido: imagem, nome, quantidade, preço e subtotal."""
        for item in Service.venda_itens(id_venda):
            produto = Service.produto_listar_id(item.get_id_produto())
            nome = produto.get_descricao() if produto else f"Produto {item.get_id_produto()}"
            col_img, col_nome, col_qtd, col_sub = st.columns([1, 4, 2, 2])
            with col_img:
                Componentes.imagem_produto(produto, largura=70)
            col_nome.write(f"**{nome}**")
            col_qtd.write(f"{item.get_qtd()} x R$ {item.get_preco():.2f}")
            col_sub.write(f"R$ {item.get_qtd() * item.get_preco():.2f}")

    @staticmethod
    def nome_do_cliente(id_cliente):
        cliente = Service.usuario_listar_id("cliente", id_cliente)
        return cliente.get_nome() if cliente else "Cliente removido"

    @staticmethod
    def nome_do_entregador(id_entregador):
        if not id_entregador:
            return "Ainda sem entregador"
        entregador = Service.usuario_listar_id("entregador", id_entregador)
        return entregador.get_nome() if entregador else "Entregador removido"
