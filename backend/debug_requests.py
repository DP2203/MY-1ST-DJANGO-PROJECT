import os
import sys
import traceback

# Ensure project path is importable
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

import django
from django.test import Client

def main():
    try:
        django.setup()
    except Exception:
        traceback.print_exc()
        return

    client = Client()
    urls = ['/', '/create/', '/register/', '/accounts/login/', '/admin/']
    for url in urls:
        try:
            resp = client.get(url)
            print('---', url, 'STATUS', resp.status_code)
            content = resp.content.decode(errors='replace')
            print(content[:800])
        except Exception:
            print('---', url, 'EXCEPTION')
            traceback.print_exc()

if __name__ == '__main__':
    main()
