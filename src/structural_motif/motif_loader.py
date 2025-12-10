import os

def load_motifs(template_dir='src/structural_motif/motif_templates'):
    """
    Load motif templates from PDB files.
    Returns dict of motif_name -> path
    """
    motifs = {}
    for filename in os.listdir(template_dir):
        if filename.endswith('.pdb'):
            motif_name = filename.replace('.pdb', '')
            motifs[motif_name] = os.path.join(template_dir, filename)
    return motifs

def parse_template_pdb(file_path):
    """
    Parse a PDB template into a simplified list of residues.
    Each residue is a dict: { 'name': 'SER', 'CA': (x, y, z) }
    """
    residues = []
    with open(file_path) as f:
        for line in f:
            if line.startswith("ATOM") and line[12:16].strip() == "CA":
                name = line[17:20].strip()
                x = float(line[30:38])
                y = float(line[38:46])
                z = float(line[46:54])
                residues.append({'name': name, 'CA': (x, y, z)})
    return residues
