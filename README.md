#  Protein-Lipid Binding Analyzer

An interactive tool for visualizing proteins and detecting structural motifs, built for the McShan Lab. Users can upload PDB files, explore proteins in 3D, and identify motifs like Serine Proteases, Aminopeptidases, and Zinc Fingers.

⚠️ Work in Progress (12/10/2025): The motif detection algorithm is functional but not fully optimized. There may be false negatives (some motifs might not be detected), and we are actively working on more accurate scanning. Some features (like SMILE file analysis and lipid classification) are currently placeholders.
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
- **Database:** MongoDB  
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