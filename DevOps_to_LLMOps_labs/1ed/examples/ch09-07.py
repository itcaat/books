layers, kv_heads, head_dim = 32, 8, 128
bytes_per_value = 2
per_token = (2 * layers * kv_heads * head_dim
             * bytes_per_value)
for n in (1, 4, 8):
    for t in (2048, 8192):
        gib = per_token * t * n / 1024**3
        print(n, t, round(gib, 2))
