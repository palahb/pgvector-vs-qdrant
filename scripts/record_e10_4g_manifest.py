"""Write data-manifests/e10_4g_rerun_0b0b905.json for the pgvector 4 GB rerun (G13) from the downloaded results and the Slurm record.

The artifact checksum is sha256 over the text lines "<sha256>  <path relative to the 4g-rerun folder>", sorted by path.
Usage: python scripts/record_e10_4g_manifest.py [--artifacts ../artifacts]
"""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--artifacts", type=Path, default=REPO.parent / "artifacts")
    a = ap.parse_args()
    root = a.artifacts / "truba-experiments/E10/0b0b905/4g-rerun"
    files = sorted(p for p in root.rglob("*") if p.is_file())
    lines = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root)}\n" for p in files)
    sacct = subprocess.run(["ssh", "truba-arf", "sacct -X -j 7085866 -n -P -o JobID,State,Elapsed,NodeList,ExitCode"],
                           capture_output=True, text=True, check=True).stdout.strip().splitlines()
    tasks = []
    for row in sacct:
        jid, state, elapsed, node, code = row.split("|")
        tasks.append({"slurm": jid, "state": state, "elapsed": elapsed, "node": node, "exit_code": code})
    analysis = json.loads((REPO / "results/derived/e10_4g_rerun_0b0b905_analysis.json").read_text())
    audit = json.loads((REPO / "results/validated/e10_4g_rerun_0b0b905_audit.json").read_text())
    manifest = {
        "schema_version": 1,
        "experiment_id": "E10_memory_limits_4g_rerun",
        "code_commit": "0b0b905c9fca9aa0350d4a392440394aa7a9a066",
        "purpose": "pgvector at the 4 GB limit (two buffer settings x three repetitions), rerun with a 48 h limit; the cells did not finish in E10's 3 h limit",
        "config": {"path": "configs/examples/e10_hamsi_4g_rerun.json", "sha256": hashlib.sha256((REPO / "configs/examples/e10_hamsi_4g_rerun.json").read_bytes()).hexdigest(),
                   "generator": "scripts/make_e10_4g_config.py"},
        "gates": {"smoke": "orchestration/gates/smoke_0b0b905... (E10 smoke job 7008296)", "pilot": "E10_memory_limits-pilot-0b0b905c-0b300a95 (job 7008303)"},
        "slurm_jobs": {"full_array": "7085866"},
        "submission": "E10_memory_limits-4g-rerun-48h",
        "remote_root": "/arf/scratch/endemir/rag_bench/results/E10_memory_limits/full/E10_memory_limits-4g-rerun-48h",
        "workspace_root": "../artifacts/truba-experiments/E10/0b0b905/4g-rerun",
        "artifact_tree": {"file_count": len(files), "sorted_file_sha256_manifest_sha256": hashlib.sha256(lines.encode()).hexdigest()},
        "planned_tasks": 6,
        "executed": {"started": 6, "completed_ok": 6},
        "tasks": tasks,
        "excluded_from_analysis": [],
        "result_audit": {"verdict": audit["verdict"], "result_files": audit["summary"]["result_files"], "errors": audit["summary"]["errors"],
                         "warnings": audit["summary"]["warnings"], "strict_warnings": True,
                         "tracked_report": "results/validated/e10_4g_rerun_0b0b905_audit.json"},
        "analysis": {"verdict": analysis["verdict"], "results_read": analysis["result_count"], "cells_with_data": len(analysis["included_cells"]),
                     "cells_missing": analysis["missing_cells"], "tracked_json": "results/derived/e10_4g_rerun_0b0b905_analysis.json",
                     "tracked_summary": "results/derived/e10_4g_rerun_0b0b905_summary.md"},
    }
    out = REPO / "data-manifests/e10_4g_rerun_0b0b905.json"
    out.write_text(json.dumps(manifest, indent=2) + "\n")
    print("wrote", out.relative_to(REPO), "files", len(files))


if __name__ == "__main__":
    main()
