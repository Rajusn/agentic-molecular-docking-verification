"""Deterministic checks for synthetic docking workflow configurations.

No molecular docking or chemistry calculations are performed.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Finding:
    code: str
    message: str

def validate(config: dict) -> list[Finding]:
    if not isinstance(config, dict):
        return [Finding('INVALID_CONFIG', 'Configuration must be an object')]
    issues = []
    for name in ('receptor', 'ligand'):
        obj = config.get(name)
        if not isinstance(obj, dict):
            issues.append(Finding('MISSING_MOLECULE', f'{name} must be an object'))
            continue
        ident = obj.get('id')
        if not isinstance(ident, str) or not ident or not all(c.isalnum() or c in '_.-' for c in ident) or '..' in ident:
            issues.append(Finding('INVALID_IDENTIFIER', f'{name}.id is invalid'))
        if obj.get('format') != 'pdbqt':
            issues.append(Finding('INVALID_FORMAT', f'{name}.format must be pdbqt for this planned workflow'))
    if config.get('engine') != 'vina':
        issues.append(Finding('UNSUPPORTED_ENGINE', 'Expected engine identifier vina'))
    box = config.get('search_box')
    if not isinstance(box, dict):
        issues.append(Finding('MISSING_BOX', 'search_box is required'))
    else:
        for key in ('center', 'size'):
            xyz = box.get(key)
            if not isinstance(xyz, list) or len(xyz) != 3 or any(type(v) not in (int, float) for v in xyz):
                issues.append(Finding('INVALID_BOX', f'{key} requires three numeric values'))
            elif key == 'size' and any(v <= 0 for v in xyz):
                issues.append(Finding('INVALID_BOX_SIZE', 'All box sizes must be positive'))
    return issues
