"""
from flask import Flask, request, jsonify, render_template
from structural_motif.motif_processor import process_pdb_file
from structural_motif.motif_loader import load_motifs
import traceback

app = Flask(__name__)

# Load motifs once at startup
MOTIFS = load_motifs()

print("All motifs before filtering:", list(MOTIFS.keys()))

if "RNA_G_Quadruplex" in MOTIFS:
    del MOTIFS["RNA_G_Quadruplex"]

print("Motifs after filtering:", list(MOTIFS.keys())) 
@app.route("/")
def index():
    return render_template("index.html")  # Make sure this exists in a 'templates' folder

@app.route("/upload", methods=["POST"])
def upload():
    if "pdb" not in request.files:
        return jsonify({"error": "No PDB file uploaded"}), 400

    file = request.files["pdb"]
    try:
        pdb_text = file.read().decode("utf-8")

        # Pass raw PDB text to motif processor
        matches = process_pdb_file(pdb_text, MOTIFS)

        return jsonify(matches)

    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
"""
from flask import Flask, request, jsonify, render_template
from structural_motif.motif_loader import load_motifs
from upload_pdb import PDBUploadService
import traceback

app = Flask(__name__)

# Load motifs once at startup
MOTIFS = load_motifs()

print("All motifs before filtering:", list(MOTIFS.keys()))

if "RNA_G_Quadruplex" in MOTIFS:
    del MOTIFS["RNA_G_Quadruplex"]

print("Motifs after filtering:", list(MOTIFS.keys()))

# Create upload service
pdb_service = PDBUploadService(MOTIFS)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    if "pdb" not in request.files:
        return jsonify({"error": "No PDB file uploaded"}), 400

    try:
        file = request.files["pdb"]
        matches = pdb_service.handle_upload(file)
        return jsonify(matches)

    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
