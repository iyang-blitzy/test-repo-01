# Quote App

FastAPI app — landing page shows Viktor Frankl quote.

## Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
# open http://localhost:8000
```

## Structure

```
app/
  main.py          # FastAPI app, mounts /static, serves /
  templates/index.html
  static/style.css
pyproject.toml
requirements.txt
```
