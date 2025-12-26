class SMILESUploadService:
    def __init__(self):
        pass

    def handle_upload(self, file):
        if file is None:
            raise ValueError("No SMILES file provided")

        smiles_text = file.read().decode("utf-8")
        if not smiles_text.strip():
            raise ValueError("Empty SMILES file")

        lines = [l for l in smiles_text.splitlines() if l.strip()]
        print("=== SMILES FILE UPLOADED ===")
        print(f"Number of SMILES entries: {len(lines)}")
        for line in lines:
            print(line)
        print("============================")

        return {
            "status": "ok",
            "message": "SMILES file uploaded successfully",
            "num_smiles": len(lines)
        }
