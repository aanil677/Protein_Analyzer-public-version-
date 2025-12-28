#  Protein-Lipid Binding Analyzer

An interactive tool for visualizing proteins and detecting structural motifs, built for the McShan Lab. Users can upload PDB files, explore proteins in 3D, and identify motifs like Serine Proteases, Aminopeptidases, and Zinc Fingers.

⚠️ Work in Progress (12/10/2025): The motif detection algorithm is functional but not fully optimized. There may be false negatives (some motifs might not be detected), and we are actively working on more accurate scanning. Some features (like SMILES file analysis and lipid classification) are currently placeholders.
---
## Features

- Upload and visualize PDB files in 3D using NGL Viewer
- Detect structural motifs (e.g., Serine Proteases, Aminopeptidases, Zinc Fingers).
- Interactive highlighting of detected motifs in the protein structure.
- Responsive, lab-themed UI with a clean, modern design.
- Future features: SMILE file analysis, lipid class mapping, improved motif detection algorithm. 
---
## Tech Stack

- **Frontend:** HTML, CSS, JavaScript  
- **Backend:** Python, Flask  
- **Libraries/Tools:** python-dotenv, pandas  


## Setup

1. **Clone the repository**
   git clone https://github.com/aanil677/protein-analyzer.git
cd protein-analyzer

2. **Install dependencies**
   pip install -r requirements.txt

## Usage

1. **Run the Flask backend**
   python main.py


2. **Open your browser and go to:**
    http://127.0.0.1:5000/

3. **Upload PDB and explore**
    - The protein will render in the 3D viewer.
    - Detected motifs appear as checkboxes/cards.
    - Click a checkbox to highlight residues in the structure.
    - Click Clear Highlights to reset.

## Files

- `main.py` - Flask application 
- `motif_processor.py` - Inverted Index algortithm
- `pdb_utils.py` - Helper class for geometrict calculations
- `motif_loader` - Extracts information from template PDBs for motif template

## Functions

### `motif_loader.py`

* `load_motifs(...)`: Loads all motif template PDB files and returns a mapping of motif names to file paths.
* `parse_template_pdb(file_path)`: Parses a motif template PDB into residue names and CA coordinates.

---

### `pdb_utils.py`

* `parse_pdb(pdb_text)`: Converts raw PDB text into a structured chain → residue representation.
* `get_chain_residues(pdb_structure, chain_id)`: Returns all residues for a given chain.
* `residue_name(residue)`: Returns the three-letter residue name.
* `residue_ca(residue)`: Returns CA atom coordinates for a residue.
* `distance(coord1, coord2)`: Computes Euclidean distance between two 3D points.
* `vector(a, b)`: Computes a vector from point `a` to point `b`.
* `angle_between_vectors(v1, v2)`: Computes the angle (degrees) between two vectors.

---

### `motif_processor.py`

* `process_pdb_file(pdb_text, motifs)`: Scans a PDB structure for sequence- and geometry-matching motifs.
* `sequence_matches(residues, template_seq)`: Checks if a residue segment matches a motif sequence.
* `geometry_matches(segment, template_residues, ...)`: Validates geometric similarity using distances and angles.

---

### `upload_pdb.py`

* `PDBUploadService`: Service wrapper for validating uploads and running motif detection.
* `handle_upload(file)`: Reads an uploaded PDB file and returns motif match results.

---
### `upload_smiles.py`
* 'SMILESUploadService' : Service wrapper for validating and processing uploaded SMILES files.
* 'handle_upload(file)': Validates that a SMILES file is provided and not empty, 
reads and decodes the file contents, parses non-empty lines as individual SMILES entries, logs uploaded SMILES strings and entry count and finally returns a status object containing upload confirmation and number of SMILES parsed
---




### `main.py`

* Initializes the Flask app, loads motifs at startup, and exposes upload and index routes.
