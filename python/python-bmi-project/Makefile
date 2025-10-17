install:
    pip install -r requirements.txt
    pip install -r requirements-dev.txt

test:
    PYTHONPATH=src pytest

coverage:
    PYTHONPATH=src pytest --cov=bmi --cov-report=term --cov-report=html

