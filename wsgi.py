import os

# Must be set BEFORE importing app.main / app.config so background threads
# are never spawned inside WSGI workers (e.g. PythonAnywhere).
os.environ.setdefault("ENABLE_BG_SCHEDULER", "0")
os.environ.setdefault("SQLITE_JOURNAL_MODE", "DELETE")

from app.main import create_app

application = create_app()
