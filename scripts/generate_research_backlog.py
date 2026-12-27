#!/usr/bin/env python3
"""Generate the Gamma-S crystallin research backlog markdown files."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

MEMBERS = [
    "Kaiden Zaborowski",
    "Suhani Patel",
    "Dagmawit Kebede",
    "Ashik Dey Rupak",
]

TASKS: list[dict[str, str]] = []


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:70] or "task"


def emit(
    category: str,
    title: str,
    description: str,
    priority: str = "medium",
    criteria: list[str] | None = None,
) -> None:
    owner = MEMBERS[len(TASKS) % len(MEMBERS)]
    TASKS.append(
        {
            "category": category,
            "title": title,
            "owner": owner,
            "priority": priority,
            "description": description,
            "criteria": "\n".join(f"- {item}" for item in (criteria or ["Document the result and link any output files."])),
        }
    )


def build_tasks() -> None:
    literature_items = [
        "gamma-S crystallin structure and stability",
        "gamma-S crystallin NMR assignments",
        "gamma-S G18V cataract mutant",
        "gamma-S G57W cataract mutant",
        "gamma-crystallin domain swapping",
        "gamma-crystallin aggregation mechanisms",
        "deamidation and crystallin aggregation",
        "liquid-liquid phase separation in crystallins",
        "alphaB-crystallin chaperone interactions",
        "disulfide-linked crystallin dimers",
        "oxidative stress in the eye lens",
        "cataract formation molecular mechanisms",
        "DTT disulfide reduction chemistry",
        "thiol-disulfide exchange reactions",
        "constant pH molecular dynamics",
        "CpHMD titration analysis",
        "pKa prediction for Aspartate and Glutamate",
        "PROPKA/H++ residue pKa methods",
        "molecular docking for cryptic sites",
        "DOCK6 receptor and sphere generation",
        "GAFF ligand parameterization",
        "AMBER tleap system preparation",
        "AmberTools cpptraj trajectory analysis",
        "MDAnalysis trajectory analysis",
        "RMSD/RMSF analysis for crystallins",
        "SASA analysis over disulfide regions",
        "PCA of protein conformational dynamics",
        "MMPBSA binding free energy estimates",
        "umbrella sampling for disulfide distances",
        "QM/MM for sulfur redox chemistry",
        "ORCA QM/MM embedding workflows",
        "NEB transition-state searches",
        "Delphi/APBS electrostatic calculations",
        "aggregation propensity predictors",
        "TANGO/PASTA/ZipperDB methods",
        "intrinsically disordered region prediction",
        "AlphaFold models for gamma crystallins",
        "Rosetta/FoldX mutation scanning",
        "SwissADME ligand properties",
        "PAINS alerts for ligand candidates",
        "scaffold-based de novo design",
        "fragment-based ligand design",
        "ZINC database mining for gammaS ligands",
        "PDB 6FD8 structural analysis",
        "Thorn 2019 gamma-S disulfide dimer paper",
        "Das 2011 gamma-crystallin aggregation paper",
        "Wesolowski/Wales/Pracht disulfide folding paper",
        "Nikoo dissertation on bio-relevant sulfur chemistry",
        "Götz/Clark/Walker AMBER QM/MM interface paper",
        "ChimeraX molecular visualization",
        "VMD visualization scripting",
        "OpenMM as an AMBER alternative",
        "CP2K/Psi4 quantum chemistry comparisons",
    ]
    for index, topic in enumerate(literature_items[:50], start=1):
        emit(
            "literature",
            f"Review literature on {topic}",
            f"Find, summarize, and connect {topic} to the gamma-S crystallin/DTT cataract project.",
            "high" if index <= 15 else "medium",
            [
                "Record citation metadata",
                "Summarize methods and key findings",
                "State relevance to gamma-S, DTT, or cataract aggregation",
                "Add notes to the literature tracker",
            ],
        )

    sequence_items = [
        "Download and annotate UniProt P22914 gamma-S crystallin sequence",
        "Map gamma-S crystallin domains and secondary structure",
        "Identify all cysteine residues in gamma-S crystallin",
        "Map candidate disulfide bonds in PDB 6FD8",
        "Compare chain A and chain B interfaces in 6FD8",
        "Validate 6FD8 biological assembly and residue numbering",
        "Annotate SSBOND records in 6FD8",
        "Map Aspartate and Glutamate residues near cysteines",
        "Map Lysine and Tyrosine titratable residues near the disulfide region",
        "Identify cataract-associated gamma-S variants",
        "Compare WT and G18V gamma-S sequences/structures",
        "Compare WT and G57W gamma-S sequences/structures",
        "Predict disorder and aggregation-prone segments",
        "Predict solvent accessibility for cysteine residues",
        "Generate a residue-level annotation table",
        "Document crystallin beta-sheet topology",
        "Map N-terminal and C-terminal domain boundaries",
        "Identify aromatic residues near the dimer interface",
        "Identify salt bridges near cysteine residues",
        "Identify hydrogen-bond networks near the disulfide",
        "Map post-translational modification motifs",
        "Scan for deamidation-prone Asn/Gln residues",
        "Scan for oxidation-prone methionine residues",
        "Compare gamma-S to other human gamma crystallins",
        "Build a sequence alignment of gamma crystallin family members",
        "Map conserved cysteine positions across gamma crystallins",
        "Identify species orthologs for structural comparison",
        "Create a reference sequence FASTA record",
        "Create a reference PDB processing checklist",
        "Document residue numbering conventions for 6FD8",
        "Create a mutation nomenclature table",
        "Map lab titration residues to sequence positions",
        "Verify chain IDs used in simulation inputs",
        "Check for missing residues or unresolved loops in 6FD8",
        "Check for alternate conformations in 6FD8",
        "Document crystallization conditions if available",
        "Record expression construct details for 6FD8",
        "Create a structure-quality summary for 6FD8",
    ]
    for index, title in enumerate(sequence_items[:35], start=1):
        emit(
            "sequence_structure",
            title,
            f"Complete the sequence/structure task: {title}.",
            "high" if index <= 12 else "medium",
        )

    ligand_items = [
        "Download DTT/ZINC895149 from ZINC20",
        "Validate DTT SMILES for all protonation states",
        "Assign formal charges for DTT_sh0/sh1/sh2",
        "Generate 3D coordinates for DTT states",
        "Convert DTT SDF files to MOL2",
        "Run antechamber/parmchk for DTT parameters",
        "Reproduce docking box generation for 6FD8",
        "Generate receptor surface and sphere files",
        "Generate grid maps for DOCK6",
        "Dock DTT_sh0 and rank poses",
        "Dock DTT_sh1 and rank poses",
        "Dock DTT_sh2 and rank poses",
        "Cluster DTT docking poses",
        "Calculate ligand RMSD between poses",
        "Fingerprint DTT-protein interactions",
        "Measure DTT distances to cysteine SG atoms",
        "Measure DTT distances to Aspartate OD atoms",
        "Measure DTT distances to Glutamate OE atoms",
        "Tabulate grid scores for all DTT states",
        "Compare DTT protonation-state properties in SwissADME",
        "Check PAINS alerts for DTT states",
        "Assess DTT solubility and logP values",
        "Search ZINC for DTT analogs",
        "Search ZINC for dual-thiol ligands",
        "Generate scaffold-based de novo candidates",
        "Generate fragment-based de novo candidates",
        "Filter ligand candidates by docking score",
        "Filter ligand candidates by PAINS and synthetic accessibility",
        "Prepare ligand parameter files for tleap",
        "Prepare ligand topology for CpHMD",
        "Document ligand atom naming conventions",
        "Map ligand residue numbers used in analysis",
        "Create a ligand-state manifest",
        "Create a ligand pose gallery figure",
        "Create a ligand interaction heatmap",
    ]
    for index, title in enumerate(ligand_items[:35], start=1):
        emit(
            "ligand_docking",
            title,
            f"Complete the ligand/docking task: {title}.",
            "high" if index <= 15 else "medium",
        )

    systems = ["apo", "dtt_sh0", "dtt_sh1", "dtt_sh2"]
    conditions = ["md", "cphmd_ph68", "cphmd_ph70", "cphmd_ph74"]
    metrics = [
        "rmsd",
        "rmsf",
        "radius_of_gyration",
        "sasa_disulfide_region",
        "hbond_network",
        "ligand_distance",
        "pca",
        "mmpbsa_estimate",
    ]
    md_candidates: list[tuple[str, str]] = []
    for system in systems:
        for condition in conditions:
            for run in range(1, 5):
                md_candidates.append(
                    (
                        f"QA and organize {system} {condition} replicate {run} trajectory",
                        f"Validate file completeness, naming, and metadata for {system} {condition} replicate {run}.",
                    )
                )
    for system in systems:
        for metric in metrics:
            md_candidates.append(
                (
                    f"Compute {metric} for {system} trajectories",
                    f"Calculate and summarize {metric} across available {system} trajectories.",
                )
            )
    md_candidates.extend(
        [
            ("Audit CpHMD titration residues near the disulfide", "Verify ASP/GLU/LYS/TYR titration assignments near cysteines."),
            ("Summarize Aspartate protonation populations", "Aggregate Aspartate protonation-state populations by pH and replicate."),
            ("Validate umbrella sampling window overlap", "Check window overlap and PMF consistency for DTT distance simulations."),
            ("Rebuild umbrella sampling path if needed", "Regenerate umbrella windows using a consistent post-MHE biased path."),
            ("Compare MDAnalysis and cpptraj outputs", "Cross-check RMSD/RMSF/SASA metrics between analysis tools."),
        ]
    )
    for index, (title, description) in enumerate(md_candidates[:80], start=1):
        emit("md_cphmd_umbrella", title, description, "high" if index <= 25 else "medium")

    qm_items = [
        "Define QM/MM boundary for gamma-S DTT system",
        "Assign link atoms for QM/MM boundary",
        "Generate ORCA input for DTT_sh0 QM region",
        "Generate ORCA input for DTT_sh1 QM region",
        "Generate ORCA input for DTT_sh2 QM region",
        "Validate QM region atom list against 6FD8 numbering",
        "Validate MM point-charge sum for QM/MM embedding",
        "Run single-point energies for protonation states",
        "Optimize QM/MM geometries for each protonation state",
        "Map Aspartate protonation states near DTT",
        "Enumerate Asp22 protonation microstates",
        "Enumerate Aspartate 183/192/194/196 protonation microstates",
        "Run relaxed scans for S-S formation/breaking coordinates",
        "Run relaxed scans for DTT thiol-disulfide exchange",
        "Set up NEB path for disulfide reduction",
        "Optimize NEB transition-state guess",
        "Calculate approximate reaction barrier",
        "Compare QM/MM energies across pH conditions",
        "Compare QM/MM results with classical MD trends",
        "Test implicit solvent vs explicit MM embedding",
        "Test different DFT functionals for sulfur chemistry",
        "Test basis-set sensitivity for DTT/Aspartate region",
        "Document ORCA version and input settings",
        "Document Amber QM/MM interface settings",
        "Create QM/MM reproducibility manifest",
        "Visualize QM/MM region coloring",
        "Export QM/MM atom lists to CSV",
        "Export electrostatic potential maps",
        "Compare Delphi and QM/MM electrostatics",
        "Identify proton transfer pathways",
        "Identify rate-limiting step candidates",
        "Relate QM/MM barriers to aggregation propensity",
        "Draft QM/MM methods paragraph",
        "Draft QM/MM results figure plan",
        "Archive ORCA outputs and logs",
    ]
    for index, title in enumerate(qm_items[:35], start=1):
        emit("qm_mm", title, f"Complete the QM/MM task: {title}.", "high" if index <= 15 else "medium")

    analysis_items = [
        "Create cysteine SG pair distance table",
        "Create disulfide bond candidate summary",
        "Create DTT state metadata table",
        "Create CpHMD run inventory table",
        "Create ligand pose ranking figure",
        "Create distance-to-disulfide time series",
        "Create RMSD time series by system",
        "Create RMSF profile by residue",
        "Create SASA profile over cysteine residues",
        "Create H-bond occupancy heatmap",
        "Create salt-bridge occupancy table",
        "Create PCA scree plot",
        "Create PCA PC1/PC2 trajectory projection",
        "Create Ramachandran plots for key residues",
        "Create ligand contact frequency heatmap",
        "Create residue-wise electrostatic surface panel",
        "Create aggregation propensity sequence logo",
        "Create mutation effect comparison figure",
        "Create multi-panel trajectory figure for paper",
        "Create SI multiplot scripts",
        "Create consistent VMD display script",
        "Create consistent PyMOL/ChimeraX figure script",
        "Create TikTok-style project video script",
        "Create 3D printable model notes",
        "Create project timeline figure",
        "Create methods checklist for paper",
        "Create results checklist for paper",
        "Create figure caption draft list",
        "Create table draft list",
        "Create SI file naming convention",
        "Create data availability statement draft",
        "Create code availability statement draft",
        "Create reproducibility checklist",
        "Create environment lockfile instructions",
        "Create HPC module load template",
        "Create Palmetto submission template",
        "Create job array template for MD runs",
        "Create post-processing queue template",
        "Create backup/restore checklist for trajectories",
        "Create figure export settings checklist",
        "Create colorblind-safe palette checklist",
        "Create final repository audit checklist",
        "Create gamma-S/DTT figure style guide",
        "Create disulfide-distance plot template",
        "Create protonation-state transition diagram",
    ]
    for index, title in enumerate(analysis_items[:45], start=1):
        emit("analysis_visualization", title, f"Complete the analysis/visualization task: {title}.", "medium")

    repro_items = [
        "Create RUN.md template for analysis scripts",
        "Create environment lockfile",
        "Record Python package versions",
        "Record external tool versions",
        "Record HPC module versions",
        "Create checksums for input PDB files",
        "Create checksums for ligand files",
        "Create checksums for trajectory outputs",
        "Create seed/randomness manifest",
        "Create command history template",
        "Create failure log template",
        "Create data provenance table",
        "Create license decision checklist",
        "Create README quickstart audit",
        "Create CONTRIBUTING.md draft",
        "Create CODEOWNERS draft",
        "Create issue templates for bugs and analyses",
        "Create milestone plan for paper",
        "Create weekly progress template",
        "Create final release checklist",
    ]
    for index, title in enumerate(repro_items[:20], start=1):
        emit("reproducibility_docs", title, f"Complete the reproducibility/docs task: {title}.", "medium")


def write_backlog(output_dir: Path) -> int:
    build_tasks()
    output_dir.mkdir(parents=True, exist_ok=True)

    for index, task in enumerate(TASKS, start=1):
        task_id = f"{index:03d}"
        path = output_dir / f"{task_id}-{slugify(task['title'])}.md"
        content = f"""# {task_id}: {task['title']}

- Category: {task['category']}
- Owner: {task['owner']}
- Priority: {task['priority']}
- Status: todo

## Objective

{task['description']}

## Acceptance criteria

{task['criteria']}
"""
        path.write_text(content, encoding="utf-8")

    return len(TASKS)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Gamma-S research backlog files.")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("docs/research-backlog"),
        help="Output directory for backlog markdown files",
    )
    args = parser.parse_args()
    count = write_backlog(args.output)
    print(f"Wrote {count} backlog files to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
