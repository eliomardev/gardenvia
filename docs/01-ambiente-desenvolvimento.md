# GardenVIA — Ambiente de Desenvolvimento

## 1. Objetivo

Este documento registra a configuração do ambiente local utilizado
para desenvolver o GardenVIA.

A filosofia do ambiente é manter uma estrutura simples, leve e
próxima do ambiente Linux que futuramente será utilizado em produção.

## 2. Arquitetura local

Windows
└── WSL2
    └── Ubuntu
        ├── Git
        ├── Docker Engine
        └── GardenVIA
            ├── Backend
            ├── Frontend
            └── Banco de Dados

O Docker Engine é executado diretamente dentro do Ubuntu/WSL2,
sem necessidade do Docker Desktop.

## 3. WSL

Distribuição:

Ubuntu 26.04 LTS

Arquitetura:

x86_64

WSL:

WSL2

Verificação no PowerShell:

    wsl -l -v

Resultado esperado:

    NAME      STATE      VERSION
    Ubuntu               2

## 4. Diretório Linux

O código-fonte do GardenVIA deve permanecer dentro do filesystem
Linux do WSL.

Diretório do projeto:

    /home/dell/gardenvia

Atalho equivalente:

    ~/gardenvia

Evitar desenvolver o projeto em:

    /mnt/c/

Isso mantém os arquivos do projeto no filesystem Linux.

## 5. Git

O Git está instalado diretamente no Ubuntu/WSL.

Verificação:

    git --version

O repositório do GardenVIA está localizado em:

    /home/dell/gardenvia/.git

Branch principal:

    main

IMPORTANTE:

Não inicializar um repositório Git em:

    /home/dell

O repositório deve existir somente dentro do diretório do projeto.

## 6. Docker

O Docker Engine está instalado diretamente no Ubuntu.

Componentes previstos:

- Docker Engine
- Docker CLI
- containerd
- Docker Buildx
- Docker Compose v2

Verificação:

    docker run hello-world

Resultado esperado:

    Hello from Docker!

O usuário `dell` pertence ao grupo `docker`, permitindo executar
comandos Docker sem utilizar sudo.

## 7. Estrutura inicial do GardenVIA

    ~/gardenvia/
    ├── backend/
    ├── frontend/
    ├── docs/
    ├── scripts/
    ├── tests/
    ├── .gitignore
    ├── README.md
    └── docker-compose.yml

### backend

API e regras de negócio.

Tecnologia prevista:

Python + FastAPI.

### frontend

Interface web do GardenVIA.

### docs

Documentação técnica e funcional.

### scripts

Scripts auxiliares de desenvolvimento, importação e manutenção.

### tests

Testes automatizados.

### docker-compose.yml

Orquestração dos serviços utilizados no desenvolvimento local.

## 8. Banco de dados previsto

O GardenVIA utilizará:

PostgreSQL + PostGIS

PostgreSQL será responsável pelos dados relacionais.

PostGIS será responsável pelos dados e consultas geoespaciais.

O banco será executado em container Docker.

## 9. Princípio de arquitetura

O GardenVIA deve começar simples.

Adicionar novos componentes somente quando houver necessidade real.

Inicialmente:

- FastAPI
- PostgreSQL
- PostGIS
- Docker
- Frontend

Não utilizar inicialmente:

- Kubernetes
- Redis
- filas
- microsserviços
- infraestrutura distribuída

## 10. Comandos úteis

Entrar no projeto:

    cd ~/gardenvia

Verificar localização:

    pwd

Verificar Git:

    git status

Verificar Docker:

    docker --version

Verificar Docker Compose:

    docker compose version

Listar containers:

    docker ps

Listar todos os containers:

    docker ps -a

## 11. Próxima etapa

A próxima etapa do ambiente será:

1. validar Docker Compose;
2. configurar o backend Python;
3. criar a aplicação FastAPI;
4. criar PostgreSQL + PostGIS;
5. conectar FastAPI ao banco;
6. criar endpoint de health check.

Esse conjunto constitui a primeira estrutura executável do GardenVIA.
