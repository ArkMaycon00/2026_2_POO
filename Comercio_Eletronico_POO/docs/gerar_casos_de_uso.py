"""Gera docs/diagrama_casos_de_uso.png e .svg (matplotlib).  Uso (dentro da pasta docs): python gerar_casos_de_uso.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Circle

AZUL, AMARELO, VERDE = "#CFF5F7", "#FFF4B0", "#C9F2C9"
fig, ax = plt.subplots(figsize=(17, 11))
ax.set_xlim(0, 34); ax.set_ylim(0, 22); ax.axis("off")

casos = {}  # nome -> (x, y)

def caso(nome, x, y, cor):
    ax.add_patch(Ellipse((x, y), 6.4, 1.9, fc=cor, ec="black", lw=1.2, zorder=3))
    ax.text(x, y, nome, ha="center", va="center", fontsize=9, zorder=4)
    casos[nome] = (x, y)

def ator(nome, x, y):
    ax.add_patch(Circle((x, y + 1.5), 0.5, fc="white", ec="black", lw=1.4, zorder=3))
    ax.plot([x, x], [y + 1.0, y - 0.3], "k", lw=1.4, zorder=3)
    ax.plot([x - 0.9, x + 0.9], [y + 0.6, y + 0.6], "k", lw=1.4, zorder=3)
    ax.plot([x, x - 0.8], [y - 0.3, y - 1.4], "k", lw=1.4, zorder=3)
    ax.plot([x, x + 0.8], [y - 0.3, y - 1.4], "k", lw=1.4, zorder=3)
    ax.text(x, y - 2.0, nome, ha="center", va="center", fontsize=11, fontweight="bold")
    return (x, y + 0.5)

def liga(a, nome, lado):
    """Liga o ator à borda esquerda (L) ou direita (R) do caso de uso."""
    (x1, y1), (x2, y2) = a, casos[nome]
    x2 += -3.2 if lado == "L" else 3.2
    ax.plot([x1, x2], [y1, y2], color="#444444", lw=0.9, zorder=1)

def liga_sair(a, x_curva):
    """Linha do ator até 'Sair do sistema', passando pela folga entre as elipses."""
    (x1, y1), (x2, y2) = a, casos["Sair do sistema"]
    ax.plot([x1, x_curva, x2], [y1, y1, y2], color="#444444", lw=0.9, zorder=1)

# ---------- Admin (esquerda) ----------
admin = ator("Admin", 2.0, 14.2)
col_admin = [("Manter o cadastro de clientes", AZUL), ("Manter o cadastro de categorias", AZUL),
             ("Manter o cadastro de produtos", AMARELO), ("Reajustar preço de produtos", AZUL),
             ("Manter o cadastro de entregadores", AMARELO), ("Distribuir entrega", AMARELO),
             ("Listar as vendas", AMARELO)]
for i, (n, c) in enumerate(col_admin):
    caso(n, 8.5, 20.2 - i * 2.2, c)
    liga(admin, n, "L")

# ---------- Visitante (esquerda, embaixo) ----------
visitante = ator("Visitante", 2.0, 2.7)
caso("Entrar no sistema", 8.5, 4.4, AZUL); liga(visitante, "Entrar no sistema", "L")
caso("Abrir conta", 8.5, 2.0, AMARELO); liga(visitante, "Abrir conta", "L")

# ---------- Cliente (direita) ----------
cliente = ator("Cliente", 32.0, 14.2)
col_cliente = [("Listar produtos", AMARELO), ("Inserir produto no carrinho", AZUL),
               ("Visualizar o carrinho", AMARELO), ("Comprar o carrinho", AZUL),
               ("Listar minhas compras", AMARELO), ("Avaliar produtos", VERDE),
               ("Visualizar perfil", AMARELO)]
for i, (n, c) in enumerate(col_cliente):
    caso(n, 25.5, 20.2 - i * 2.2, c)
    liga(cliente, n, "R")

# ---------- Entregador (direita, embaixo) ----------
entregador = ator("Entregador", 32.0, 2.7)
caso("Visualizar minhas entregas", 25.5, 4.4, AMARELO); liga(entregador, "Visualizar minhas entregas", "R")
caso("Confirmar entrega", 25.5, 2.0, AMARELO); liga(entregador, "Confirmar entrega", "R")
liga(entregador, "Visualizar perfil", "R")

# ---------- Sair do sistema (compartilhado) ----------
caso("Sair do sistema", 17.0, 9.0, AZUL)
liga_sair(admin, 13.0)
liga_sair(cliente, 21.0)
liga_sair(entregador, 21.0)

# ---------- legenda ----------
legenda = [(AZUL, "Caso de uso já existente, sem alteração"),
           (AMARELO, "Caso de uso novo ou alterado na Tarefa Final (I a XI)"),
           (VERDE, "Nova funcionalidade (XII): avaliar produtos recebidos")]
for i, (cor, txt) in enumerate(legenda):
    ax.add_patch(plt.Rectangle((12.2, 18.6 - i * 1.0), 0.9, 0.5, fc=cor, ec="black"))
    ax.text(13.4, 18.85 - i * 1.0, txt, va="center", fontsize=9)
ax.text(17, 21.6, "Diagrama de casos de uso - Sistema de Comércio Eletrônico", ha="center", fontsize=14, fontweight="bold")
fig.savefig("diagrama_casos_de_uso.png", dpi=150, bbox_inches="tight")
fig.savefig("diagrama_casos_de_uso.svg", bbox_inches="tight")
