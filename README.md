# Quote App

FastAPI app — landing page shows Viktor Frankl quote; `/hi` is a colorful component sandbox.

## Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
# open http://localhost:8000
```

## Structure

```
app/
  main.py          # FastAPI app, mounts /static, serves / and /hi
  components.py    # catalogue of the components /hi renders
  templates/index.html
  templates/hi.html
  templates/components/   # the nine fragments /hi renders
  static/style.css
  static/hi.css
pyproject.toml
requirements.txt
```
