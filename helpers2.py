import random

def getData():
    data = ["apple", "pomegrante", "cherry"]
    idx = random.randint(0, len(data)-1)
    return data[idx]
