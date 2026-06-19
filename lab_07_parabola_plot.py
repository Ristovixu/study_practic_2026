"""Тема 1.7: линейный график функции y = x^2 на отрезке [-10, 10]."""

import matplotlib.pyplot as plt
import numpy as np


def main() -> None:
    x_values = np.arange(-10, 11, 1)
    y_values = x_values**2

    plt.figure(figsize=(8, 5))
    plt.plot(x_values, y_values, marker="o", color="navy", linewidth=2)
    plt.title("График функции y = x^2")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid(True, alpha=0.35)
    plt.tight_layout()
    plt.savefig("tema_1_7_parabola.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
