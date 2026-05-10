import json
from src.pipeline import run_pipeline


def load_data(path):
    with open(path, "r") as f:
        return json.load(f)


if __name__ == "__main__":
    data = load_data("data/orders.json")
    result = run_pipeline(data)

    print(result)