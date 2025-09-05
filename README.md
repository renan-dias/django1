# Sisnema

Projeto Django para ensino de CRUD com interface moderna, integração com TMDB e Bootstrap 5.

## Funcionalidades
- Cadastro, edição e exclusão de filmes
- Busca e preenchimento automático de filmes via TMDB
- Carrossel de filmes populares do TMDB na home
- Interface responsiva e elegante
- Estruturas e campos em português

## Como rodar
1. Instale as dependências:
   ```bash
   pip install django django-bootstrap-v5 requests
   ```
2. Execute as migrações:
   ```bash
   python manage.py migrate
   ```
3. Inicie o servidor:
   ```bash
   python manage.py runserver
   ```
4. Acesse em http://localhost:8000

## Admin
- Crie um superusuário para acessar o admin:
  ```bash
  python manage.py createsuperuser
  ```

## TMDB
- A busca e o carrossel usam a API pública do TMDB (chave já configurada no código).

---
Projeto didático para introdução ao Django.
