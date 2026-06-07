# Sistema Integrado Correios

Sistema web para gestão integrada de usuários, documentos administrativos e comprovantes. Desenvolvido com Django e containerizado com Docker.

---

## Tecnologias

- Python 3.13
- Django 5.1.6
- Django Jazzmin
- SQLite
- Docker / Docker Compose

---

## Funcionalidades

- Gestão de usuários com controle de acesso
- Upload e gerenciamento de documentos administrativos
- Registro e consulta de comprovantes
- Painel administrativo customizado

---

## Pré-requisitos

- Docker instalado
- Docker Compose instalado
- Git instalado

---

## Instalação e execução

Clone o repositório:

```bash
git clone https://github.com/F90Sistema/sistema-integrado-correrios.git
cd sistema-integrado-correrios
```

Suba os containers:

```bash
docker compose up -d --build
```

Rode as migrations:

```bash
docker compose exec correrios python manage.py migrate
```

Crie o superusuário:

```bash
docker compose exec correrios python manage.py createsuperuser
```

Acesse o sistema em `http://localhost:8005/` e o painel administrativo em `http://localhost:8005/admin/`.

---

## Comandos úteis

```bash
# Subir os containers
docker compose up -d

# Parar os containers
docker compose down

# Ver logs em tempo real
docker compose logs -f correrios

# Rodar migrations
docker compose exec correrios python manage.py migrate

# Acessar o shell do Django
docker compose exec correrios python manage.py shell
```

---

## Estrutura do Projeto

```
sistema-integrado-correrios/
├── config/              # Configurações do Django
├── usuarios/            # Gestão de usuários
├── comprovantes/        # Comprovantes
├── documentos_admin/    # Documentos administrativos
├── media/               # Arquivos de mídia
├── docker-compose.yml
├── Dockerfile
├── manage.py
└── requirements.txt
```

---

## Contribuindo

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feat/nova-funcionalidade`)
3. Commit suas alterações (`git commit -m 'feat: adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feat/nova-funcionalidade`)
5. Abra um Pull Request

---

Desenvolvido por [F90Sistema](https://github.com/F90Sistema)
