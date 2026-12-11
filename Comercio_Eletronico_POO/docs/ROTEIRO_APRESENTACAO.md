# Roteiro de apresentação — Sistema de Comércio Eletrônico (POO)

Tempo sugerido: 10 a 15 minutos. Em cada parte: **o que dizer**, **o que mostrar** e **onde está no código**.

---

## 1. Abertura (1 min)

**Dizer:** "É um sistema de comércio eletrônico feito em Python com Streamlit. Tem 4 tipos de usuário: **visitante, cliente, entregador e admin**. Os dados ficam em arquivos JSON. O projeto evoluiu das Listas 07 a 12, e esta é a Tarefa Final."

**Mostrar:** os dois diagramas da pasta `docs/`: `diagrama_casos_de_uso.png` e `diagrama_classes_dominio.png`.

Nos casos de uso, as cores significam: azul = já existia, amarelo = novo ou alterado, verde = nova funcionalidade.

---

## 2. A ideia central: o código em camadas (2 min)

Desenhe ou aponte este esquema:

```
index.py  →  templates/ (telas)  →  service.py (regras)  →  models/ (entidades + DAOs)  →  arquivos .json
```

| Camada | Pasta/arquivo | Responsabilidade |
|---|---|---|
| Tela | `templates/` | Só mostra e coleta dados. Não tem regra de negócio. |
| Regras | `service.py` | Valida e decide ("só avalia produto entregue", "não exclui entregador com entregas"). |
| Modelo | `models/` | Entidades (`Produto`, `Venda`...) e DAOs (gravam e leem JSON). |

**Frase-chave:** "A tela nunca fala direto com o arquivo. Ela chama o `Service`, o `Service` aplica as regras e chama o DAO."

---

## 3. Correção pedida na Lista 10: uma página por arquivo (2 min)

**Dizer:** "Antes, as telas estavam em 3 arquivos grandes. Agora cada caso de uso tem seu arquivo e sua classe."

**Mostrar** a pasta `templates/`:

```
templates/
  visitante/   entrarui.py, abrircontaui.py
  admin/       manterclienteui.py, manterentregadorui.py, mantercategoriaui.py,
               manterprodutoui.py, reajustarprecoui.py, distribuirentregaui.py, listarvendasui.py
  cliente/     listarprodutoui.py, visualizarcarrinhoui.py, listarcomprasui.py, avaliarprodutoui.py
  entregador/  minhasentregasui.py, confirmarentregaui.py
  perfilui.py  componentes.py
```

- O nome do arquivo é o nome do caso de uso do diagrama.
- O `index.py` tem um dicionário `MENUS` que liga cada texto do menu à sua página. Para criar uma página nova, basta criar o arquivo e colocá-lo nesse dicionário.
- `componentes.py` guarda pedaços de tela repetidos, como mostrar a imagem do produto e a lista de itens de um pedido.

---

## 4. Orientação a objetos no projeto (3 min)

Esta é a parte que o professor mais vai querer ouvir.

### Herança (Lista 12)
1. **`Usuario` → `Cliente` e `Entregador`** (`models/usuario.py`)
   - Os dados comuns (nome, e-mail, telefone, senha) e as validações ficam em `Usuario`.
   - `Cliente` e `Entregador` têm 3 linhas cada: só definem o `rotulo`, que aparece nas mensagens de erro.
2. **`DAO` → `ClienteDAO`, `ProdutoDAO`...** (Lista 12B, `models/dao.py`)
   - Todo o código de gravar, ler, inserir, atualizar e excluir está na classe `DAO`.
   - Cada DAO filho só informa `arquivo` e `classe`. Por exemplo: `arquivo = "clientes.json"`, `classe = Cliente`.
3. **`ManterUsuarioUI` → `ManterClienteUI` e `ManterEntregadorUI`**
   - O cadastro de clientes e o de entregadores são a mesma tela, reaproveitada por herança.

### Encapsulamento
Os atributos são privados (`self.__preco`) e só se acessa por `get_` e `set_`. Os `set_` validam, por exemplo: preço negativo gera `ValueError`.

### Enum
`SituacaoPedido` (REALIZADO, ENVIADO, ENTREGUE) evita escrever textos soltos no código.

### Regra dentro da própria entidade
`Venda.enviar_para()` e `Venda.confirmar_entrega()` controlam as transições. Não dá para entregar um pedido que não foi enviado.

---

## 5. Demonstração ao vivo (5 min)

Comando para rodar: `streamlit run index.py`

Siga **esta ordem**, porque cada passo prepara o próximo:

| # | Quem | O que fazer | Item da tarefa |
|---|---|---|---|
| 1 | Admin (`admin` / `admin`) | Criar uma **categoria** | — |
| 2 | Admin | **Cadastro de Produtos** → Inserir, **com imagem** | I |
| 3 | Visitante | **Abrir conta** como *Entregador* | V |
| 4 | Visitante | **Abrir conta** como *Cliente* | V |
| 5 | Cliente | **Listar Produtos** (mostra as imagens), adicionar ao carrinho | II |
| 6 | Cliente | **Visualizar Carrinho** (com imagens) → Confirmar compra | III |
| 7 | Cliente | **Minhas Compras**: situação "Pedido realizado" e itens com imagem | IV |
| 8 | Admin | **Distribuir Entregas**: escolher pedido e entregador | VIII |
| 9 | Admin | **Listar Vendas**: situação "Pedido enviado" | IX |
| 10 | Entregador | **Minhas Entregas** e depois **Confirmar Entrega** | X, XI |
| 11 | Entregador | **Meu Perfil**: alterar um dado | VI |
| 12 | Cliente | **Avaliar Produtos** (agora liberado) e ver a nota em Listar Produtos | XII |

Um bom momento de efeito é tentar avaliar **antes** da entrega. O sistema recusa, e isso mostra a regra de negócio funcionando.

---

## 6. Cada item da tarefa: onde está no código

| Item | O que foi feito | Arquivos principais |
|---|---|---|
| I | Admin envia imagem ao cadastrar ou atualizar produto | `manterprodutoui.py`, `models/imagemdao.py`, `Produto.imagem` |
| II | Imagem na lista de produtos | `listarprodutoui.py` |
| III | Imagem no carrinho | `visualizarcarrinhoui.py` |
| IV | Compras com situação e itens com imagem | `listarcomprasui.py`, `Componentes.itens_do_pedido` |
| V | Abrir conta como cliente ou entregador | `abrircontaui.py`, `Service.abrir_conta` |
| VI | Cliente e entregador editam o próprio perfil | `perfilui.py`, `Service.perfil_atualizar` |
| VII | Admin gerencia entregadores | `manterentregadorui.py` |
| VIII | Admin atribui pedido a entregador | `distribuirentregaui.py`, `Service.entrega_distribuir` |
| IX | Vendas mostram a situação | `listarvendasui.py` |
| X | Entregador vê seus pedidos | `minhasentregasui.py` |
| XI | Entregador confirma entrega | `confirmarentregaui.py`, `Venda.confirmar_entrega` |
| XII | **Avaliação de produtos** | `avaliarprodutoui.py`, `models/avaliacao.py` |

---

## 7. Detalhes que mostram domínio do assunto (2 min)

1. **Como a imagem é guardada**
   - O arquivo vai para a pasta `imagens/` com o nome `produto_<id>.png`.
   - No JSON fica só o nome do arquivo.
   - O sistema confere o formato, o tamanho (até 5 MB) e os primeiros bytes do arquivo, para não aceitar um `.txt` renomeado.
2. **Situação do pedido**
   - Fluxo: `REALIZADO → ENVIADO → ENTREGUE`.
   - Compra feita = REALIZADO. O admin distribui = ENVIADO. O entregador confirma = ENTREGUE.
3. **E-mail é o login**
   - Não pode repetir entre cliente, entregador e admin (`Service.__garantir_email_livre`).
4. **Integridade**
   - Não se exclui entregador com entregas atribuídas, cliente com vendas, nem produto já vendido.
5. **Compatibilidade**
   - Os JSON antigos continuam funcionando: `from_json` usa valores padrão quando o campo novo não existe.

---

## 8. Nova funcionalidade (XII): como justificar a escolha (1 min)

"Escolhi **avaliação de produtos** porque ela usa o fluxo novo de entregas: o cliente só avalia o que **já recebeu**. Cria uma entidade nova (`Avaliacao`), com seu DAO, e aparece em outra tela, mostrando a nota média na lista de produtos. Também incluí busca por nome e filtro por categoria na listagem."

---

## 9. Possíveis perguntas do professor

**Por que o `Service` existe?**
Para a tela não conter regras. Assim dá para trocar a interface sem mexer nas regras.

**Por que `Cliente` e `Entregador` são tão curtos?**
Porque herdam tudo de `Usuario`. Se fossem classes separadas, o código ficaria duplicado.

**Como o DAO genérico sabe qual classe criar?**
Pelo atributo `classe` do DAO filho. O DAO chama `cls.classe.from_json(...)`, que é o polimorfismo em ação.

**O que é `__init_subclass__` no DAO?**
É chamado quando uma classe herda de `DAO`. Ele dá a cada filho a sua própria lista `objetos`, para os dados de clientes não se misturarem com os de produtos.

**Por que a imagem não fica dentro do JSON?**
Porque arquivos de imagem são grandes. Guardar o nome do arquivo deixa o JSON leve.

**Como evitar que o entregador confirme pedido de outro?**
`Service.entrega_confirmar` confere se o pedido pertence àquele entregador.

**Onde estão os testes?**
Os fluxos completos foram testados em simulação: cadastro, compra, distribuição, entrega e avaliação.

---

## 10. Encerramento (30 s)

"O sistema cobre os 12 itens da tarefa, separa telas, regras e persistência, usa herança em três pontos (`Usuario`, `DAO` e a tela de cadastro), e as telas estão em um arquivo por caso de uso, como foi pedido na correção."

---

### Checklist antes de apresentar
- [ ] Rodar `pip install -r requirements.txt` e `streamlit run index.py` e testar antes.
- [ ] Ter 1 ou 2 imagens de produto prontas no computador.
- [ ] Deixar os diagramas de `docs/` abertos em outra janela.
- [ ] Se quiser começar do zero, apague o conteúdo dos `.json` (deixe `[]`) e os arquivos da pasta `imagens/` (mantenha o `.gitkeep`).
