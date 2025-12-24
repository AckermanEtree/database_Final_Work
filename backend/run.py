import os
from app import create_app


def load_env(path: str) -> None:
  if not os.path.exists(path):
    return
  with open(path, "r", encoding="utf-8") as handle:
    for raw_line in handle:
      line = raw_line.strip()
      if not line or line.startswith("#") or "=" not in line:
        continue
      key, value = line.split("=", 1)
      key = key.strip()
      value = value.strip().strip("\"").strip("'")
      os.environ.setdefault(key, value)


load_env(os.path.join(os.path.dirname(__file__), ".env"))

app = create_app()

if __name__ == "__main__":
  app.run(host="0.0.0.0", port=5001, debug=True)
