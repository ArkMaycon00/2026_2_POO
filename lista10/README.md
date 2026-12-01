# POO — Lista 10 — Controle de Sessão

Sistema de comércio eletrônico desenvolvido em Python com Streamlit, dando continuidade à estrutura da Lista 09 do repositório-base.

## Como executar

1. Abra a pasta do projeto no VS Code.
2. (Opcional) Crie e ative um ambiente virtual.
3. Instale as dependências:

```bash
pip install -r requirements.txt
```

4. Execute:

```bash
streamlit run index.py
```

## Perfis e acesso

- **Visitante:** pode abrir uma conta e entrar no sistema.
- **Admin:** entre usando o e-mail `admin`. Conforme o enunciado, esse e-mail identifica o administrador.
- **Cliente:** entre com o e-mail e a senha cadastrados.

## Funcionalidades

- Cadastro de conta e autenticação.
- Controle de sessão com `st.session_state`.
- Menu lateral (`st.sidebar`) com páginas conforme o perfil.
- Admin: cadastro de clientes, categorias e produtos; reajuste de preços; visualização das vendas.
- Cliente: listar produtos, adicionar ao carrinho, visualizar carrinho, comprar e listar compras.
- Persistência em arquivos JSON.

## Organização

- `index.py`: interface Streamlit e navegação.
- `service.py`: regras de negócio e casos de uso.
- `models/`: entidades, DAO genérico e DAOs específicos.
- `templates/`: pacote reservado para telas/componentes separados.
- `*.json`: persistência local.

Cada classe Python está em seu próprio arquivo. A aplicação utiliza imports entre os módulos conforme a necessidade.
