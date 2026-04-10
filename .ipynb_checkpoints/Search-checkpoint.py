from rdkit import Chem
from rdkit.Chem import AllChem
import numpy as np
import h5py


DB_FILE = "fingerprints.h5"

with h5py.File(DB_FILE, "r") as hf:
    X = hf["fingerprints"][:]          
    counts = hf["counts"][:]           
    ids = hf["ids"][:].astype(str)
    smiles = [s.decode() for s in hf["smiles"][:]]

    fp_size = hf.attrs.get("fp_size", X.shape[1])
    radius = hf.attrs.get("radius", 2)

print(f"Loaded {len(X)} molecules")
print(f"Fingerprint size: {fp_size}, Radius: {radius}")

X = X.astype(np.float32)
counts = counts.astype(np.float32)

def search(query_smiles, top_n=10):
    mol = Chem.MolFromSmiles(query_smiles)
    if mol is None:
        raise ValueError("Invalid SMILES!")


    fpgen = AllChem.GetMorganGenerator(radius=radius, fpSize=fp_size)
    query_fp = fpgen.GetFingerprint(mol)

 
    q = np.array(list(map(int, query_fp.ToBitString())), dtype=np.float32)

    a = q.sum()           
    b = counts           
    c = X @ q            

    tanimoto = c / (a + b - c)

    
    order = np.argsort(tanimoto)[::-1][:top_n]

    results = []
    for i in order:
        results.append((ids[i], tanimoto[i], smiles[i]))

    return results


if __name__ == "__main__":
    query = "Cc1ccc(C(=O)c2ccc(-n3ncc(=O)[nH]c3=O)cc2)cc1" 

    print(f"\nTop matches for: {query}\n")

    results = search(query)

    for rank, (mol_id, sim, smi) in enumerate(results, start=1):
        print(f"Rank {rank} | ID: {mol_id} | Similarity: {sim:.4f} | SMILES: {smi}")

        