"""Run with: python app.py"""
import json
from pathlib import Path
from src.evaluation import evaluate
from src.validator import validate

if __name__ == '__main__':
    sample = json.loads(Path(__file__).with_name('data').joinpath('sample_configuration.json').read_text())
    print('Baseline validation:', [v.code for v in validate(sample)])
    print(json.dumps(evaluate(sample), indent=2))
