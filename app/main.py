from fastapi import FastAPI

app = FastAPI(title='Defense analyzer',
            description='Парсинг логов с FFlogs для рассчета выживание рейда',
            debug=True
            )