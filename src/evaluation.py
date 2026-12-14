"""A smoke-test demonstration only; not scientific benchmark outcomes."""
from .validator import validate
from .fault_injection import inject

FAULTS = ('invalid_ligand_format', 'missing_receptor', 'negative_box_size', 'unsupported_engine', 'unsafe_identifier')

def evaluate(base: dict) -> dict:
    scenarios = [(False, base)] + [(True, inject(base, fault)) for fault in FAULTS]
    tp = fp = fn = tn = 0
    for truth, scenario in scenarios:
        detected = bool(validate(scenario))
        if truth and detected: tp += 1
        elif truth: fn += 1
        elif detected: fp += 1
        else: tn += 1
    return {'status':'synthetic smoke test only','n_scenarios':len(scenarios), 'TP':tp,'FP':fp,'FN':fn,'TN':tn,
            'precision':tp/(tp+fp) if tp+fp else None, 'recall':tp/(tp+fn) if tp+fn else None}
