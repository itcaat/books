nvidia-smi
nvidia-smi --query-gpu=name,memory.total,memory.used \
  --format=csv
nvidia-smi topo -m
