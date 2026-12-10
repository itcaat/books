# Separate NVIDIA environment, not required on a Mac.
vllm serve /models/verified-model \
  --host 127.0.0.1 --port 8000 \
  --served-model-name ops-model \
  --max-model-len 4096
