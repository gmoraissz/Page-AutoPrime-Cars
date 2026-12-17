# AutoPrime — site de vendas de carros (Django)

## Como rodar

### Windows (PowerShell)

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt

$env:POSTGRES_DB = "autoprime"
$env:POSTGRES_USER = "postgres"
$env:POSTGRES_PASSWORD = "sua_senha"
$env:POSTGRES_HOST = "localhost"
$env:POSTGRES_PORT = "5432"

python manage.py makemigrations carros
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Linux/macOS

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

export POSTGRES_DB=autoprime
export POSTGRES_USER=postgres
export POSTGRES_PASSWORD=sua_senha
export POSTGRES_HOST=localhost
export POSTGRES_PORT=5432

python manage.py makemigrations carros
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- Site: http://127.0.0.1:8000/
- Admin (cadastre os carros e leia os contatos): http://127.0.0.1:8000/admin/

## Estrutura

```
autoprime_projeto/
├── manage.py
├── requirements.txt
├── autoprime/            # projeto principal (settings, urls, wsgi/asgi)
├── carros/               # app: models, views, forms, urls, admin e templates
│   └── templates/carros/
│       ├── vendas_carros.html
│       └── detalhe_carro.html
├── static/img/           # hero-carro.jpg e sem-foto.jpg (placeholders)
└── media/                # fotos enviadas pelo admin (criada automaticamente)
```

## Variáveis de ambiente (produção)

| Variável | Exemplo |
|---|---|
| `DJANGO_SECRET_KEY` | uma chave longa e aleatória |
| `DJANGO_DEBUG` | `0` |
| `DJANGO_ALLOWED_HOSTS` | `meusite.com.br,www.meusite.com.br` |
| `POSTGRES_DB` | `autoprime` |
| `POSTGRES_USER` | `postgres` |
| `POSTGRES_PASSWORD` | senha do usuário PostgreSQL |
| `POSTGRES_HOST` | `localhost` |
| `POSTGRES_PORT` | `5432` |
