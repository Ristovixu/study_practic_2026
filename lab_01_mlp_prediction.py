"""Тема 1.1: обучение MLPClassifier и прогноз класса для точки [1.5, 2.0]."""

import numpy as np
from sklearn.neural_network import MLPClassifier


def build_training_sample() -> tuple[np.ndarray, np.ndarray]:
    features = np.array(
        [
            [1.0, 2.0],
            [2.0, 3.0],
            [3.0, 1.0],
            [4.0, 2.0],
        ],
        dtype=float,
    )
    labels = np.array([0, 0, 1, 1])
    return features, labels


def train_model(features: np.ndarray, labels: np.ndarray) -> MLPClassifier:
    model = MLPClassifier(
        hidden_layer_sizes=(4,),
        activation="relu",
        solver="lbfgs",
        random_state=7,
        max_iter=3000,
    )
    model.fit(features, labels)
    return model


if __name__ == "__main__":
    x_train, y_train = build_training_sample()
    classifier = train_model(x_train, y_train)
    answer = classifier.predict(np.array([[1.5, 2.0]], dtype=float))
    print(int(answer[0]))
