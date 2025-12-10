import math

def residue_ca(residue):
    """Return the coordinates of the CA atom for a residue dict."""
    return residue.get('CA', None)

def distance(coord1, coord2):
    """Compute Euclidean distance between two coordinates."""
    if coord1 is None or coord2 is None:
        return None
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(coord1, coord2)))

def vector(a, b):
    """Return vector from point a to b."""
    return [b[i] - a[i] for i in range(3)]

def angle_between_vectors(v1, v2):
    """Return angle in degrees between two vectors."""
    dot = sum(a*b for a, b in zip(v1, v2))
    norm1 = math.sqrt(sum(a*a for a in v1))
    norm2 = math.sqrt(sum(a*a for a in v2))
    if norm1 == 0 or norm2 == 0:
        return None
    cos_theta = max(min(dot / (norm1 * norm2), 1.0), -1.0)
    return math.degrees(math.acos(cos_theta))

def residue_name(residue):
    """Return the 3-letter residue name."""
    return residue.get('name', '')

def get_chain_residues(pdb_structure, chain_id):
    """Return a list of residue dicts for the given chain."""
    for chain in pdb_structure['chains']:
        if chain['id'] == chain_id:
            return chain['residues']
    return []
def parse_pdb(pdb_text):
    """
    Convert PDB text to structured dict:
    {
        'chains': [
            {
                'id': 'A',
                'residues': [
                    {'name': 'SER', 'number': 1, 'CA': [x,y,z], ...},
                    ...
                ]
            },
            ...
        ]
    }
    """
    chains = {}
    for line in pdb_text.splitlines():
        if line.startswith("ATOM") and line[12:16].strip() == "CA":
            chain_id = line[21]
            res_num = int(line[22:26].strip())
            res_name = line[17:20].strip()
            x = float(line[30:38])
            y = float(line[38:46])
            z = float(line[46:54])

            residue = {'name': res_name, 'number': res_num, 'CA': [x, y, z]}
            if chain_id not in chains:
                chains[chain_id] = {'id': chain_id, 'residues': []}
            chains[chain_id]['residues'].append(residue)

    return {'chains': list(chains.values())}
