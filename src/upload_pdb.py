
from structural_motif.motif_processor import process_pdb_file

class PDBUploadService:
    def __init__(self, motifs):
        self.motifs = motifs

    def handle_upload(self, file):
        """
        file: Flask/Werkzeug FileStorage
        returns: motif matches dict
        """
        if file is None:
            raise ValueError("No PDB file provided")

        pdb_text = file.read().decode("utf-8")

        if not pdb_text.strip():
            raise ValueError("Empty PDB file")

        return process_pdb_file(pdb_text, self.motifs)
