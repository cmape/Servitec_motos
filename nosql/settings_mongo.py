# Ejemplo: si quieres un settings específico para Mongo (opcional)
from servitec_motos.settings import *
import dj_database_url
DATABASES = {
    'default': dj_database_url.parse('mongodb+srv://user:pass@cluster0.mongodb.net/servitec_motos', conn_max_age=600)
}
