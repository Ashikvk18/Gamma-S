# Disulfide / Cysteine Summary — PDB 6FD8

## Inputs

- Asymmetric unit: `data/raw/6FD8.pdb`
- Biological assembly 1: `data/raw/6FD8.pdb1`
- Scan script: `scripts/cysteine_disulfide_scan.py`
- Pair tables: `analysis/cysteine_pairs.csv` (asymmetric unit),
  `analysis/cysteine_pairs_assembly1.csv` (biological assembly 1)

## Key finding

The deposited asymmetric unit contains two chains (A and B), but chain B is
related to the biological dimer by a crystallographic translation
(`REMARK 350` BIOMT: `19.74574, 23.45172, -44.41958`). Inter-chain SG-SG
distances computed from the raw asymmetric unit are therefore not
biologically meaningful. All inter-chain conclusions below use biological
assembly 1 (`6FD8.pdb1`).

## Confirmed disulfides

| Pair | Type | SG-SG distance | Evidence |
|------|------|----------------|----------|
| A22–A26 | intra-chain (chain A) | 2.037 Å (SSBOND 2.04) | SSBOND record + assembly scan |
| A24–B24 | inter-chain | 2.035 Å (SSBOND 2.03) | SSBOND record + assembly scan |
| B22–B26 | intra-chain (chain B) | 2.036 Å (SSBOND 2.04) | SSBOND record + assembly scan |

The inter-chain Cys24–Cys24 disulfide is the domain-swapping/oxidation
interface relevant to gamma-S dimer formation and cataract-associated
aggregation.

## Cysteine inventory

- 14 cysteine SG atoms total (7 per chain: Cys22, Cys24, Cys26, Cys36,
  Cys82, Cys114, Cys129).
- Cys114 and Cys129 have no SG–SG partner within 10 Å and are the free
  (non-disulfide) cysteines in the deposited structure.
- 23 SG–SG pairs ≤ 10 Å in the biological assembly.

## Notable non-bonded close contacts (≤ ~5 Å)

| Pair | Distance | Note |
|------|----------|------|
| A22–A82 | 3.733 Å | Cys82 packs near the A-chain disulfide motif |
| A26–A82 | 4.727 Å | same region |
| B22–B82 | 3.593 Å | chain-B equivalent |
| B26–B82 | 4.480 Å | chain-B equivalent |
| A26–B26 | 5.652 Å | inter-chain proximity across the dimer interface |

Cys82 is not disulfide-bonded in the deposited structure but sits within
~4–5 Å of both Cys22 and Cys26 on each chain, making it a candidate for
oxidative modification or disulfide reshuffling under stress.

## Reproduce

```bash
python scripts/fetch_pdb.py 6FD8 --assembly 1 --output data/raw/6FD8.pdb1
python scripts/cysteine_disulfide_scan.py data/raw/6FD8.pdb1 \
    --output analysis/cysteine_pairs_assembly1.csv --max-distance 10
```
