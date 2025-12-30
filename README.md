# Teste Docker Simples

Script mínimo para testar execução de containers Docker.

## Pré-requisitos

- Docker instalado e rodando

## Como usar

### 1. Construir a imagem:
```bash
docker build -t teste-docker .
```

### 2. Executar o container:
```bash
docker run --rm teste-docker
```

### Ou fazer tudo em um comando:
```bash
docker build -t teste-docker . && docker run --rm teste-docker
```

## O que o script faz?

O script `hello.py` simplesmente:
- Imprime uma mensagem de boas-vindas
- Mostra a versão do Python
- Exibe informações da plataforma
- Mostra a data/hora atual

## Estrutura

```
.
├── Dockerfile      # Configuração do container
├── hello.py        # Script Python simples
├── .dockerignore   # Arquivos ignorados no build
└── README.md       # Este arquivo
```

