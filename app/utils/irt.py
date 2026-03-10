import math

def update_ability(theta, difficulty, correct):
    lr = 0.1

    probability = 1 / (1 + math.exp(-(theta - difficulty)))

    if correct:
        theta = theta + lr * (1 - probability)
    else:
        theta = theta - lr * probability

    return max(0.1, min(theta, 1.0))