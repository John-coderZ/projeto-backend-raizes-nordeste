As tabelas do banco de dados são geradas automaticamente pelo SQLAlchemy (Create All) na inicialização da aplicação (main.py). Não foram utilizadas ferramentas de migração externa para esta versão do protótipo."
Isso mostra para o professor que você sabe o que é uma migração, mas optou pela criação automática para o MVP (Produto Mínimo Viável).

[RAIZ DO PROJETO]
│
├── .env.example          <-- Configurações de Segurança (LGPD)
├── .gitignore            <-- Filtro de arquivos para o Git
├── raizes.db             <-- Banco de Dados SQLite (Persistência)
│
├── app/                  <-- Coração da Aplicação
│   ├── core/             <-- Segurança (JWT) e Configurações
│   ├── models/           <-- Tabelas do Banco (User, Pedido)
│   ├── schemas/          <-- Validação de Dados (Pydantic)
│   └── main.py           <-- Ponto de Entrada (Rotas da API)
│
├── docs/                 <-- Documentação e Prints de Teste
│   └── schema.sql        <-- Planta baixa do Banco de Dados
│
├── migrations/           <-- Histórico de alterações do Banco
└── postman/              <-- Arquivos para testes de integração

Projeto Back-end - Rede Raízes do NordesteProjeto multidisciplinar desenvolvido para a trilha de Back-end (ADS - UNINTER).TecnologiasPython FastAPI SQLite Como rodarInstale as dependências: pip install -r requirements.txtInicie a API: uvicorn app.main:app --reloadAcesse o Swagger em: http://127.0.0.1:8000/docs 
