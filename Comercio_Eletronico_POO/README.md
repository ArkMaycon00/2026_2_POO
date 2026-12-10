# Sistema de Comércio Eletrônico — POO

Projeto final desenvolvido em Python com Streamlit, seguindo a organização geral do repositório de referência do professor: `index.py` como ponto de entrada, telas separadas em `templates/`, entidades em `models/`, persistência em `dao/` e arquivos de dados em `data/`.

## Executar

No terminal, dentro desta pasta:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run index.py
```

## Perfis de acesso

- **Administrador:** e-mail `admin`, senha `admin`.
- **Cliente:** pode abrir uma conta pela tela inicial.
- **Entregador:** pode abrir uma conta selecionando o perfil Entregador.

## Funcionalidades solicitadas na Tarefa Final

- Cadastro de produtos com imagem e exibição das imagens no catálogo, carrinho e compras.
- Cadastro de entregadores e alteração dos próprios dados.
- Gerenciamento de entregadores pelo administrador.
- Distribuição de pedidos para entregadores.
- Acompanhamento dos estados `pedido realizado`, `pedido enviado` e `pedido entregue`.
- Consulta das entregas atribuídas e confirmação da entrega pelo entregador.
- Listagem de vendas com a situação da entrega.

As funcionalidades anteriores de cadastro, carrinho e compra foram mantidas para que o fluxo de pedidos continue funcionando.

## Organização

- `models/`: classes de domínio (Cliente, Categoria, Produto, Venda, VendaItem e Entregador).
- `dao/`: classes DAO responsáveis pela leitura e gravação dos dados.
- `templates/`: telas da aplicação, com um arquivo separado para cada funcionalidade.
- `data/`: arquivos JSON usados para persistência local.
- `imagens/`: imagens cadastradas para os produtos.
- `diagrams/`: os dois diagramas solicitados no trabalho, com versões PNG e fontes editáveis.
- `service.py`: regras de negócio e validações.
- `index.py`: ponto de entrada, menus e navegação entre as telas.

## Diagramas entregues

1. `diagrams/diagrama_casos_de_uso.png` — diagrama de casos de uso.
2. `diagrams/diagrama_classes_dominio.png` — diagrama de classes de domínio.

Os arquivos `.dot` e `.puml` são as fontes editáveis dos diagramas.

Os dados são armazenados localmente nos arquivos JSON da pasta `data/`. Não apague esses arquivos nem a pasta `imagens/` após cadastrar informações.
