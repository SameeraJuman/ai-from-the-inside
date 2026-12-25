x = 2
target = 10
w = 3
b = 1
learning_rate = 0.01

# calc output and returns the loss
def get_loss(w, b): 
    output = (x * w) + b            # x as the input
    loss = (output - target) **2
    return loss

for i in range(100):
    output = (x * w) + b
    error = output - target
    gradient_w = (2 * error) * x
    gradient_b = (2 * error) * 1

    # update w and b
    w = w - (learning_rate * gradient_w)
    b = b - (learning_rate * gradient_b)

    print(f"\nStep number: {i}")
    print(f"w (weight): {w}")
    print(f"b (bias): {b}")
    print(f"loss: {get_loss(w, b)}")



