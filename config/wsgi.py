import os
import shutil
from pathlib import Path
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

if os.environ.get('VERCEL') or os.environ.get('VERCEL_ENV'):
    tmp_db = Path('/tmp/db.sqlite3')
    seed_db = Path(__file__).resolve().parent.parent / 'seed_db.sqlite3'
    if not tmp_db.exists():
        if seed_db.exists():
            shutil.copy2(seed_db, tmp_db)
        else:
            import django
            from django.core.management import call_command
            django.setup()
            call_command('migrate', interactive=False)
            call_command('seed_data')

application = get_wsgi_application()
app = application
