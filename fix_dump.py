import os
import django
from django.core.management import call_command

# Define as configurações do seu projeto
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# Abre o arquivo com o encoding correto (UTF-8 puro) e salva os dados
with open('core/fixtures/initial_data.json', 'w', encoding='utf-8') as f:
    call_command('dumpdata', 'core', indent=2, stdout=f)

print("✅ Fixture gerada com sucesso em UTF-8!")