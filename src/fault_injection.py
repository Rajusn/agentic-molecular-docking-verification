"""Controlled synthetic configuration errors."""
from copy import deepcopy

def inject(config: dict, name: str) -> dict:
    x = deepcopy(config)
    if name == 'invalid_ligand_format':
        x['ligand']['format'] = 'txt'
    elif name == 'missing_receptor':
        x.pop('receptor', None)
    elif name == 'negative_box_size':
        x['search_box']['size'] = [-1, 20, 20]
    elif name == 'unsupported_engine':
        x['engine'] = 'other'
    elif name == 'unsafe_identifier':
        x['receptor']['id'] = '../private'
    else:
        raise ValueError(f'Unknown fault: {name}')
    return x
