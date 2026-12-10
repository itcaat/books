python server.py --port 8080
# Second terminal:
curl http://127.0.0.1:8080/health
curl -H 'Content-Type: application/json' \
  -d '{"question":"504 gateway","namespace":"lab"}' \
  http://127.0.0.1:8080/ask
curl http://127.0.0.1:8080/metrics
