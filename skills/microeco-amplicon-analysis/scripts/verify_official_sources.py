#!/usr/bin/env python3
"""Verify that the cloned official microeco sources and key files are present."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parent.parent
SOURCES = SKILL_ROOT / "references" / "sources"

REQUIRED = {
    "tutorial/README.md": "microeco_tutorial",
    "tutorial/15-Pipeline.Rmd": "tutorial pipeline examples",
    "tutorial/08-file2meco.Rmd": "QIIME 2 import examples",
    "tutorial/03-Composition-based_class.Rmd": "composition examples",
    "tutorial/04-Diversity-based_class.Rmd": "diversity examples",
    "tutorial/05-Model-based_class.Rmd": "model-based examples",
    "tutorial/06-Explainable_class.Rmd": "environment and explanation examples",
    "tutorial/11-meconetcomp.Rmd": "network comparison examples",
    "tutorial/09-Otherdata.Rmd": "ITS/fungi examples",
    "protocol/README.md": "protocol overview",
    "protocol/Rcode/Step2_Import_amplicon_files.R": "amplicon import",
    "protocol/Rcode/Step3_Preprocess_microtable.R": "preprocessing",
    "protocol/Rcode/Step4_Normalization.R": "normalization",
    "protocol/Rcode/Step7_AlphaDiversity_calc.R": "alpha diversity",
    "protocol/Rcode/Step8_AlphaDiversity_diff.R": "alpha diversity tests",
    "protocol/Rcode/Step10_BetaDiversity_withoutEnv.R": "beta diversity",
    "protocol/Rcode/Step11_BetaDiversity_withEnv.R": "beta diversity and environment",
    "protocol/Rcode/Step12_Diffabund_ASV.R": "ASV differential abundance",
    "protocol/Rcode/Step14_Diffabund_highlevel.R": "high-level differential abundance",
    "protocol/Rcode/Step19_ML_Classifi_ASV.R": "ASV machine learning",
    "protocol/Rcode/Step22_ML_Regress_Genus.R": "genus regression",
    "microeco/DESCRIPTION": "microeco package metadata",
    "microeco/R/microtable.R": "microtable source",
    "file2meco/DESCRIPTION": "file2meco package metadata",
    "file2meco/man/qiime2meco.Rd": "QIIME 2 import help",
}

KEY_PATTERNS = {
    "protocol/Rcode/Step2_Import_amplicon_files.R": "qiime2meco(",
    "protocol/Rcode/Step3_Preprocess_microtable.R": "filter_pollution(",
    "protocol/Rcode/Step4_Normalization.R": "trans_norm$new(",
    "protocol/Rcode/Step7_AlphaDiversity_calc.R": "cal_alphadiv(",
    "protocol/Rcode/Step10_BetaDiversity_withoutEnv.R": "trans_beta$new(",
    "protocol/Rcode/Step12_Diffabund_ASV.R": "trans_diff$new(",
    "protocol/Rcode/Step19_ML_Classifi_ASV.R": "trans_classifier$new(",
    "tutorial/15-Pipeline.Rmd": "trans_network$new(",
}


def read_version(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")
    match = re.search(r"^Version:\s*(\S+)", text, re.MULTILINE)
    return match.group(1) if match else "unknown"


def git_commit(repo: Path) -> str:
    try:
        result = subprocess.run(
            ["git", "-C", str(repo), "rev-parse", "HEAD"],
            check=True,
            capture_output=True,
            text=True,
            timeout=10,
        )
        return result.stdout.strip()
    except Exception:
        return "not available"


def main() -> int:
    missing: list[str] = []
    for rel, label in REQUIRED.items():
        path = SOURCES / rel
        if not path.exists():
            missing.append(f"missing: {rel} ({label})")

    for rel, pattern in KEY_PATTERNS.items():
        path = SOURCES / rel
        if path.exists() and pattern not in path.read_text(encoding="utf-8", errors="replace"):
            missing.append(f"pattern not found: {pattern!r} in {rel}")

    print(f"skill_root={SKILL_ROOT}")
    for repo in ("tutorial", "protocol", "microeco", "file2meco"):
        repo_path = SOURCES / repo
        print(f"{repo}: commit={git_commit(repo_path)}")

    microeco_version = read_version(SOURCES / "microeco" / "DESCRIPTION")
    file2meco_version = read_version(SOURCES / "file2meco" / "DESCRIPTION")
    print(f"microeco_version={microeco_version}")
    print(f"file2meco_version={file2meco_version}")

    if missing:
        print("FAIL")
        for item in missing:
            print(f"  - {item}")
        return 1

    print("PASS: official sources and key files are present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
