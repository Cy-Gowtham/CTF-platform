from pathlib import Path
import os,subprocess,sys,threading,webbrowser
os.chdir(Path(__file__).resolve().parent)
def manage(*args):
    subprocess.run([sys.executable,'manage.py',*args],check=True)
manage('migrate','--noinput')
os.environ['DJANGO_SETTINGS_MODULE']='portal.settings'
import django
django.setup()
from arena.models import Challenge
if not Challenge.objects.exists():
    manage('loaddata','starter')
import socket

with socket.socket() as s:
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]

url = f"http://127.0.0.1:{port}/"

print(f"Starting RiftCTF at {url}")

threading.Timer(
    3, lambda: webbrowser.open(url)
).start()

manage(
    'runserver',
    f'127.0.0.1:{port}',
    '--insecure',
    '--noreload'
)