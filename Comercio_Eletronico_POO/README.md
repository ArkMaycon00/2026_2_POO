# Sistema de Comércio Eletrônico — POO (Listas 07 a 12 + Tarefa Final)

Projeto único que reúne a evolução das atividades de Programação Orientada a Objetos: programação em camadas, manutenção de cadastros, carrinho e vendas, controle de sessão lançamento/tratamento de exceções e herança na camada de persistência.

## Executar

```powershell
python -m pip install -r requirements.txt
python -m streamlit run index.py
```

Acesse o endereço local apresentado pelo Streamlit (normalmente http://localhost:8501).

## Acessos

- Administrador: e-mail `admin`, senha `admin`.
- Cliente: crie uma conta na tela inicial e entre com e-mail e senha cadastrados.
- Cadastros antigos da Lista 10 sem campo de senha recebem a senha temporária `1234` na leitura. Altere-a pelo cadastro administrativo.

## Funcionalidades reunidas

- **Lista 07 — Camadas e CRUD:** inserir, listar, consultar, atualizar e excluir clientes, categorias e produtos; reajustar preços.
- **Evolução do comércio eletrônico:** persistência JSON, DAOs, carrinho, remoção de itens, compra, baixa de estoque e histórico de vendas.
- **Lista 10 — Controle de sessão:** visitante, administrador e cliente; páginas diferentes por perfil usando `st.session_state` e `st.sidebar`.
- **Lista 11 — Exceções:** validação nas entidades, regras de negócio na Service e mensagens de erro na interface.

- **Lista 12B — Herança na persistência:** toda a funcionalidade comum (`abrir`, `salvar`, `inserir`, `listar`, `listar_id`, `atualizar`, `excluir`) está na classe genérica `DAO`. Os DAOs específicos herdam tudo e informam apenas `arquivo` e `classe`.

## Regras da Lista 11

- Cliente: nome, e-mail, telefone e senha não podem ficar vazios; e-mail não pode ser duplicado no cadastro ou atualização.
- Categoria: descrição obrigatória e única; não pode ser excluída se houver produtos vinculados.
- Produto: descrição obrigatória e única; preço e estoque não podem ser negativos; produto usado em carrinho ou venda não pode ser excluído.
- Venda: data não pode estar no futuro.
- Item de venda: quantidade deve ser positiva e preço não pode ser negativo.
- Cliente com carrinho ou vendas não pode ser excluído.
- Compra verifica o estoque de todos os itens antes de baixar qualquer quantidade.
- Reajuste percentual zero não é permitido.
- A interface captura as exceções e apresenta o motivo ao usuário.

## Estrutura

- `models/`: entidades encapsuladas, DAO genérico e DAOs específicos (herdeiros de `DAO`).
- `docs/`: diagrama de classes da camada de persistência (`diagrama_persistencia.png`, fonte Graphviz em `.dot`).
- `templates/`: telas de autenticação, administração e cliente.
- `service.py`: regras e operações do sistema.
- `index.py`: navegação e controle de sessão.
- `*.json`: dados persistidos localmente.

Cada classe fica em seu próprio arquivo. Os módulos importam apenas as classes de que precisam. Não existem pastas separadas por número de lista; o código compartilhado está centralizado.

> Os arquivos JSON são iniciados vazios. Não os apague depois de cadastrar dados, pois eles armazenam os registros do sistema.

## Camada de persistência (Lista 12B)

![Diagrama de classes da persistência](docs/diagrama_persistencia.png)

`DAO` é abstrata e usa `__init_subclass__` para dar a cada DAO filho sua própria lista `objetos`. Para criar um novo DAO basta herdar de `DAO` e definir `arquivo` e `classe`:

```python
class ClienteDAO(DAO):
    arquivo = "clientes.json"
    classe = Cliente
```

## Tarefa Final

Novidades: imagens nos produtos, cadastro e perfil de **entregadores**, **distribuição e confirmação de entregas** com situação do pedido (realizado, enviado, entregue) e **avaliação de produtos** (nova funcionalidade).

- Páginas separadas em um arquivo por caso de uso: `templates/visitante`, `templates/admin`, `templates/cliente`, `templates/entregador`.
- `Cliente` e `Entregador` herdam de `Usuario`; os cadastros de ambos reutilizam `ManterUsuarioUI`.
- Imagens dos produtos ficam em `imagens/` (gerenciadas por `models/imagemdao.py`).
- Diagramas em `docs/`: casos de uso, classes de domínio e persistência.
- Roteiro de apresentação: `docs/ROTEIRO_APRESENTACAO.md`.
