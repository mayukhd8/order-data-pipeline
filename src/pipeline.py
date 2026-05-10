from src.clean import clean
from src.transform import transform
from src.analyze import analyze


def run_pipeline(data):
    valid, invalid = clean(data)
    transformed = transform(valid)
    analysis = analyze(transformed)

    return {
        "analysis": analysis,
        "invalid_orders": invalid
    }