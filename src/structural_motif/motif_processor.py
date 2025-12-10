

from .pdb_utils import distance, residue_ca, get_chain_residues, residue_name, vector, angle_between_vectors, parse_pdb
from .motif_loader import parse_template_pdb

# Testing-friendly tolerances
DISTANCE_TOLERANCE = 5.0  # Å
ANGLE_TOLERANCE = 30.0    # degrees

def process_pdb_file(pdb_text, motifs):
    
    pdb_structure = parse_pdb(pdb_text)
    results = {}

    for motif_name, motif_file in motifs.items():
        # Skip RNA_G_Quadruplex if needed
        if motif_name == "RNA_G_Quadruplex":
            continue

        results[motif_name] = {"positions": [], "count": 0}
        template_residues = parse_template_pdb(motif_file)
        template_seq = [res['name'].upper() for res in template_residues]

        for chain in pdb_structure['chains']:
            residues = get_chain_residues(pdb_structure, chain['id'])
            for i in range(len(residues) - len(template_seq) + 1):
                segment = residues[i:i+len(template_seq)]
                if sequence_matches(segment, template_seq) and geometry_matches(segment, template_residues):
                    # Save residue numbers for highlighting
                    res_nums = [r['number'] for r in segment]
                    results[motif_name]["positions"].append(res_nums)
                    results[motif_name]["count"] += 1

    return results


def sequence_matches(residues, template_seq):
    for r, t in zip(residues, template_seq):
        if residue_name(r).upper() != t:
            return False
    return True


def geometry_matches(segment, template_residues, distance_tolerance=DISTANCE_TOLERANCE, angle_tolerance=ANGLE_TOLERANCE):
    
    # Check distances
    for i in range(len(segment)):
        for j in range(i + 1, len(segment)):
            dist_seg = distance(residue_ca(segment[i]), residue_ca(segment[j]))
            dist_temp = distance(residue_ca(template_residues[i]), residue_ca(template_residues[j]))
            if dist_seg is None or abs(dist_seg - dist_temp) > distance_tolerance:
                return False

    # Check angles (for triples)
    if len(segment) >= 3:
        for i in range(len(segment) - 2):
            v1_seg = vector(residue_ca(segment[i]), residue_ca(segment[i + 1]))
            v2_seg = vector(residue_ca(segment[i + 1]), residue_ca(segment[i + 2]))
            v1_temp = vector(residue_ca(template_residues[i]), residue_ca(template_residues[i + 1]))
            v2_temp = vector(residue_ca(template_residues[i + 1]), residue_ca(template_residues[i + 2]))
            angle_seg = angle_between_vectors(v1_seg, v2_seg)
            angle_temp = angle_between_vectors(v1_temp, v2_temp)
            if angle_seg is None or abs(angle_seg - angle_temp) > angle_tolerance:
                return False

    return True
