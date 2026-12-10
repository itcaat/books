w = 0.0
x, y = 2.0, 4.0
lr = 0.05
for step in range(8):
    pred = w * x
    loss = (pred - y) ** 2
    grad = 2 * x * (pred - y)
    print(step, round(w, 4), round(loss, 4))
    w -= lr * grad
print('inference:', round(w * 3, 4))
