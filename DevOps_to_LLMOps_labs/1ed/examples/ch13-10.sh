# Local test: select an installed model.
ollama list
export MODEL='YOUR_INSTALLED_MODEL'
export BASE_URL='http://127.0.0.1:11434/v1'
curl -fsS "$BASE_URL/models"
