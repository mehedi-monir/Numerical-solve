import numpy as np
import matplotlib.pyplot as plt

# Function
def f(x):
    return x**2 - 2

# Derivative of the function
def df(x):
    return 2*x

# Newton-Raphson Method
def newton_raphson(f, df, x0, tol=1e-5, max_iter=100):
    for i in range(max_iter):
        x1 = x0 - f(x0)/df(x0)
        if abs(f(x1)) < tol:
            return x1
        x0 = x1
    return None  # যদি নির্দিষ্ট সীমার মধ্যে সমাধান না পাওয়া যায়

# Initial guess
root = newton_raphson(f, df, x0=1)

# Plotting
if root is not None:
    x = np.arange(0, 3, 0.1)
    y = f(x)

    plt.plot(x, y, label='f(x) = x^2 - 2')
    plt.axhline(0, color='red', linestyle='--')
    plt.axvline(root, color='purple', linestyle='--', label=f'Root = {root:.5f}')
    plt.scatter(root, f(root), color='blue', zorder=5)

    plt.legend()
    plt.grid()
    plt.show()
else:
    print("Root not found within iteration limit.")
