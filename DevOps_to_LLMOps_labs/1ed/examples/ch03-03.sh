curl --max-time 120 -sS \
  http://127.0.0.1:11434/api/chat \
  -H 'Content-Type: application/json' \
  -d '{"model":"qwen2.5:0.5b", 
       "messages":[{"role":"user", 
       "content":"Explain HTTP 504 in one sentence."}],
       "stream":false,
       "options":{"num_predict":80}}'
