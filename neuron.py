x = 2
target = 10
w = 3
b = 1
learning_rate = 0.01
nudge = 0.001

# calc output and returns the loss
def get_loss(w, b): 
    output = (x * w) + b            # x as the input
    loss = (output - target) **2
    return loss

for i in range(100):
    gradient_w = ((get_loss(w + nudge, b) - get_loss(w, b)) / nudge)      # gradient for w
    gradient_b = ((get_loss(w, b + nudge) - get_loss(w, b)) / nudge)      # gradient for b

    # update w and b
    w = w - (learning_rate * gradient_w)
    b = b - (learning_rate * gradient_b)

    print(f"\nStep number: {i}")
    print(f"w (weight): {w}")
    print(f"b (bias): {b}")
    print(f"loss: {get_loss(w, b)}")



