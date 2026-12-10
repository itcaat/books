arrival = [6, 6, 12, 12, 12, 6, 6, 6, 6]
queue = 0
for second, incoming in enumerate(arrival, 1):
    accepted = min(incoming, max(0, 10 - queue))
    rejected = incoming - accepted
    queue += accepted
    served = min(queue, 8)
    queue -= served
    print(second, 'waiting', queue, 'rejected', rejected)
