"""Write the manifests of the E10 NVMe set on orfoz (pilot and full) from the downloaded results and the Slurm record (G14).

Artifact checksum: sha256 over the text lines "<sha256>  <path relative to the stage folder>", sorted by path.
The node storage evidence (lsblk of every node a task ran on) is added by --storage-jobs once those checks have run.
Usage: python scripts/record_e10_orfoz_manifest.py [--artifacts ../artifacts] [--storage-jobs 7114917,...]
"""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
STAGES = {
    "pilot": {"job": "7086040", "submission": "E10_memory_limits-orfoz-nvme-pilot", "tasks": 3, "folder": "orfoz-pilot",
              "config": "configs/examples/e10_orfoz_nvme_pilot.json", "cells": None},
    "full": {"job": "7086042", "submission": "E10_memory_limits-orfoz-nvme-full", "tasks": 36, "folder": "orfoz-full",
             "config": "configs/examples/e10_orfoz_nvme_full.json", "cells": None},
}


def sh(cmd):
    return subprocess.run(["ssh", "truba-arf", cmd], capture_output=True, text=True, check=True).stdout.strip()


def storage_evidence(jobs):
    out = {}
    for job in jobs:
        text = sh(f"cat /arf/scratch/endemir/rag_bench/logs/rb_storage_o_{job}.out")
        node = next(l for l in text.splitlines() if l.startswith("node=")).split()[0].split("=")[1]
        root_src = ""
        lines = text.splitlines()
        for i, l in enumerate(lines):
            if l.startswith("== findmnt"):
                root_src = lines[i + 2].split()[1]
                break
        rota = {l.split()[0]: l.split("=")[1] for l in lines if " rotational=" in l}
        out[node] = {"job": job, "tmp_source": root_src, "rotational": rota, "has_nvme_device": any(l.startswith("/dev/nvme") for l in lines)}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--artifacts", type=Path, default=REPO.parent / "artifacts")
    ap.add_argument("--storage-jobs", default="")
    a = ap.parse_args()
    storage = storage_evidence([j for j in a.storage_jobs.split(",") if j]) if a.storage_jobs else None
    for stage, s in STAGES.items():
        root = a.artifacts / "truba-experiments/E10/0b0b905" / s["folder"]
        files = sorted(p for p in root.rglob("*") if p.is_file())
        lines = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(root)}\n" for p in files)
        rows = [r.split("|") for r in sh(f"sacct -X -j {s['job']} -n -P -o JobID,State,Elapsed,NodeList,ExitCode").splitlines()]
        tasks = [{"slurm": r[0], "state": r[1], "elapsed": r[2], "node": r[3], "exit_code": r[4]} for r in rows]
        audit = json.loads((REPO / f"results/validated/e10_orfoz_nvme_{stage}_0b0b905_audit.json").read_text())
        manifest = {
            "schema_version": 1,
            "experiment_id": f"E10_memory_limits_orfoz_nvme_{stage}",
            "code_commit": "0b0b905c9fca9aa0350d4a392440394aa7a9a066",
            "platform": {"partition": "orfoz", "node_shape": "2 sockets x 56 cores, SMT off, 256 GB (scontrol show node orfoz211)",
                         "request": "-c 112 --mem=230G", "storage_note": "NVMe on orfoz183 (docs/STORAGE_CHECK.md); every node used is checked in `storage`"},
            "purpose": "E10 memory-limit matrix repeated on the orfoz partition (NVMe), same commit, configs and seeds as the hamsi set; a separate platform, never pooled with hamsi",
            "config": {"path": s["config"], "sha256": hashlib.sha256((REPO / s["config"]).read_bytes()).hexdigest(), "generator": "scripts/make_e10_orfoz_config.py"},
            "gates": {"smoke": "E10 smoke of commit 0b0b905 (job 7008296)", "pilot": "E10_memory_limits-pilot-0b0b905c-0b300a95 (hamsi); the orfoz pilot ran alongside the full array as a canary"},
            "slurm_jobs": {"array": s["job"]},
            "submission": s["submission"],
            "remote_root": f"/arf/scratch/endemir/rag_bench/results/E10_memory_limits/{stage}/{s['submission']}",
            "workspace_root": f"../artifacts/truba-experiments/E10/0b0b905/{s['folder']}",
            "artifact_tree": {"file_count": len(files), "sorted_file_sha256_manifest_sha256": hashlib.sha256(lines.encode()).hexdigest()},
            "planned_tasks": s["tasks"],
            "executed": {"started": len(tasks), "completed_ok": sum(t["state"] == "COMPLETED" for t in tasks)},
            "tasks": tasks,
            "excluded_from_analysis": [],
            "result_audit": {"verdict": audit["verdict"], "result_files": audit["summary"]["result_files"], "errors": audit["summary"]["errors"],
                             "warnings": audit["summary"]["warnings"], "strict_warnings": True,
                             "tracked_report": f"results/validated/e10_orfoz_nvme_{stage}_0b0b905_audit.json"},
        }
        if stage == "full":
            an = json.loads((REPO / "results/derived/e10_orfoz_nvme_full_0b0b905_analysis.json").read_text())
            manifest["analysis"] = {"verdict": an["verdict"], "results_read": an["result_count"], "cells_with_data": len(an["included_cells"]),
                                    "cells_missing": an["missing_cells"], "tracked_json": "results/derived/e10_orfoz_nvme_full_0b0b905_analysis.json",
                                    "tracked_summary": "results/derived/e10_orfoz_nvme_full_0b0b905_summary.md"}
        if storage is not None:
            used = sorted({t["node"] for t in tasks})
            manifest["storage"] = {n: storage.get(n, "check pending (job queued)") for n in used}
        out = REPO / f"data-manifests/e10_orfoz_nvme_{stage}_0b0b905.json"
        out.write_text(json.dumps(manifest, indent=2) + "\n")
        print("wrote", out.relative_to(REPO), "files", len(files))


if __name__ == "__main__":
    main()
