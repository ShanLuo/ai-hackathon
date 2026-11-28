"""Instructor-only: reproduce the bundled real-data sample from OpenML v1."""
from pathlib import Path
import argparse
import hashlib
import json
import urllib.request
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    41214: ("freMTPL2freq", "f8875568bf0ca622929105197e2db613"),
    41215: ("freMTPL2sev", "24cc74449e3931cb1aad0d43a12e7a6e"),
}
RISK_FIELDS = ["Area", "VehPower", "VehAge", "DrivAge", "BonusMalus",
               "VehBrand", "VehGas", "Density", "Region"]


def read_arff(path):
    """Read these two simple numeric/quoted-categorical ARFF files only."""
    headers = []
    with path.open(encoding="utf-8") as stream:
        for i, line in enumerate(stream):
            if line.lower().startswith("@attribute"):
                headers.append(line.split()[1])
            if line.strip().lower() == "@data":
                skiprows = i + 1
                break
        else:
            raise ValueError("Missing @data header")
    return pd.read_csv(path, skiprows=skiprows, names=headers, quotechar="'")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path, default=ROOT/"data"/"raw")
    parser.add_argument("--rows", type=int, default=50000)
    parser.add_argument("--seed", type=int, default=2026)
    args = parser.parse_args()
    raw = args.raw_dir
    raw.mkdir(parents=True, exist_ok=True)
    sources = []
    for dataset_id, (name, md5) in SOURCES.items():
        metadata_path = raw / f"{dataset_id}_metadata.json"
        if not metadata_path.exists():
            with urllib.request.urlopen(
                f"https://www.openml.org/api/v1/json/data/{dataset_id}", timeout=90) as r:
                metadata_path.write_bytes(r.read())
        meta = json.loads(metadata_path.read_text())["data_set_description"]
        if meta["licence"] != "CC0" or str(meta["version"]) != "1":
            raise ValueError("Review changed dataset licence/version before distributing")
        path = raw / f"{dataset_id}.arff"
        if not path.exists():
            with urllib.request.urlopen(meta["url"], timeout=180) as r:
                path.write_bytes(r.read())
        if hashlib.md5(path.read_bytes()).hexdigest() != md5:
            raise ValueError(f"Source checksum mismatch for {name}; do not silently update")
        sources.append({"openml_id": dataset_id, "name": name, "version": 1,
                        "licence": meta["licence"], "url": meta["url"],
                        "md5": md5, "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    freq = read_arff(raw/"41214.arff")
    sev = read_arff(raw/"41215.arff")
    assert freq.IDpol.is_unique and (freq.Exposure > 0).all()
    assert sev.ClaimAmount.notna().all() and (sev.ClaimAmount >= 0).all()
    orphan_rows = int((~sev.IDpol.isin(freq.IDpol)).sum())
    costs = sev.groupby("IDpol").agg(
        ClaimAmount=("ClaimAmount", "sum"), ClaimCount=("ClaimAmount", "size"))
    df = freq.rename(columns={"ClaimNb": "ReportedClaimCount"}).join(costs, on="IDpol")
    df[["ClaimCount", "ClaimAmount"]] = df[["ClaimCount", "ClaimAmount"]].fillna(0)
    df["ClaimCount"] = df.ClaimCount.astype(int)
    mismatches = int(df.ClaimCount.ne(df.ReportedClaimCount).sum())
    # A conservative proxy for repeated risks: all identical risk profiles stay
    # together. This cannot identify every repeated driver in anonymised data.
    keys = df[RISK_FIELDS].astype(str).agg("|".join, axis=1)
    df["GroupID"] = keys.map(lambda s: hashlib.sha256(s.encode()).hexdigest()[:16])
    if not 1000 <= args.rows <= len(df):
        raise ValueError("Choose between 1,000 and the source policy count")
    df = df.sample(args.rows, random_state=args.seed).sort_values("IDpol").reset_index(drop=True)
    buckets = df.GroupID.map(lambda s: int(s, 16) % 10000)
    split = np.where(buckets < 6000, "train", np.where(buckets < 8000, "validation", "test"))
    data = ROOT/"data"
    private = ROOT/"private"
    private.mkdir(exist_ok=True)
    report = {"seed": args.seed, "source_policies": len(freq), "source_cost_records": len(sev),
        "unmatched_cost_records_excluded": orphan_rows,
        "policies_with_reported_vs_cost_record_count_difference": mismatches,
        "exposures_over_one_year_retained": int((freq.Exposure>1).sum()),
        "sample_policies": len(df), "sources": sources,
        "sampling": "Uniform random sample of policies; no outcome balancing or capping",
        "split": "SHA256 of all nine risk fields; modulo 10000: <6000 train, <8000 validation, else test",
        "target": "ClaimCount = number of matched rows in freMTPL2sev; not original ClaimNb",
        "files": {}}
    for part in ["train", "validation", "test"]:
        subset = df.loc[split==part].copy()
        if part == "test":
            labels = subset[["IDpol", "Exposure", "ClaimCount", "ClaimAmount", "GroupID"]]
            labels.to_csv(private/"test_labels.csv.gz", index=False,
                          compression={"method":"gzip", "mtime":0})
            subset = subset.drop(columns=["ClaimCount", "ClaimAmount", "ReportedClaimCount"])
        filename = f'{"test_features" if part=="test" else part}.csv.gz'
        path = data/filename
        subset.to_csv(path, index=False, compression={"method":"gzip", "mtime":0})
        report["files"][filename] = {"rows": len(subset), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    (data/"manifest.json").write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
