"""Ignition technical note 3: does the objective of track S2 predict how hard a shape's coils are?

Track S2 of problem P1 maximises the minimum normalised magnetic gradient scale length of a boundary, as a stand-in
for coils that are easy to build. CoilStellaration publishes coil sets optimised with DESC for 14,496 boundaries of
the ConStellaration data set, under requirements drawn at random. This script joins the two public data sets and
measures how the field error of those coil sets goes with the gradient length of their boundary.

    python analysis/note_003_gradient_length_coils.py \
        --coils <dir with CoilStellaration results/*.parquet> --boundaries <dir with ConStellaration data/*.parquet> \
        --records <records repo> --out <report>/data

Data, both under the MIT licence, at the revisions this note used:
    https://huggingface.co/datasets/proxima-fusion/coilstellaration  518e95068887fb4a539f01cd5a319b42c27f355b  (results/)
    https://huggingface.co/datasets/proxima-fusion/constellaration   3346beff09e2e57f2b568d49e08e899c82900367  (data/)
Needs numpy, pandas and pyarrow, and the Ignition code repository on the Python path for the records loader
(it is found automatically when this file sits in the repository's analysis/ folder). Downloaded files are data:
read them with `python -I` from another directory.
"""

from __future__ import annotations

import argparse
import glob
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent   # the code repository, when this file is in its analysis/ folder
COILS_REV = "518e95068887fb4a539f01cd5a319b42c27f355b"
BOUNDARIES_REV = "3346beff09e2e57f2b568d49e08e899c82900367"
L = "metrics.minimum_normalized_magnetic_gradient_scale_length"
FE = "desc_metrics/normalized_field_error/mean"
TOL = 0.01          # a requirement counts as met within 1 percent
GOOD_FE = 0.01      # a field error of 1 percent
BANDS = [(0, 2), (2, 4), (4, 6), (6, 8), (8, 10), (10, 12), (12, 15)]
SEED = 20261129
BOOT = 200
# the other quantities problem P1 computes for a boundary, to compare as single predictors
OTHERS = [("aspect ratio", "metrics.aspect_ratio", None), ("largest elongation", "metrics.max_elongation", None),
          ("edge mirror ratio", "metrics.edge_magnetic_mirror_ratio", None),
          ("edge rotational transform per field period", "metrics.edge_rotational_transform_over_n_field_periods", "abs"),
          ("quasi-isodynamic residual", "metrics.qi", "log"), ("average triangularity", "metrics.average_triangularity", None),
          ("vacuum magnetic well", "metrics.vacuum_well", None),
          ("flux compression in bad curvature", "metrics.flux_compression_in_regions_of_bad_curvature", None)]
S2 = [("aspect ratio at most 10", lambda b: b["metrics.aspect_ratio"] <= 10),
      ("rotational transform per field period at least 0.25",
       lambda b: b["metrics.edge_rotational_transform_over_n_field_periods"].abs() >= 0.25),
      ("quasi-isodynamic residual at most 1e-4", lambda b: b["metrics.qi"] <= 1e-4),
      ("edge mirror ratio at most 0.2", lambda b: b["metrics.edge_magnetic_mirror_ratio"] <= 0.2),
      ("largest elongation at most 5", lambda b: b["metrics.max_elongation"] <= 5)]


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def spearman(x, y) -> float:
    return float(np.corrcoef(pd.Series(np.asarray(x)).rank().to_numpy(), pd.Series(np.asarray(y)).rank().to_numpy())[0, 1])


def boot(df: pd.DataFrame, x: str, y: str, rng) -> tuple[float, float]:
    """A 95 percent interval for Spearman's rho from resampling boundaries, since a boundary's coil sets are not
    independent of each other."""
    groups = [g for _, g in df.groupby("bid", sort=False).indices.items()]
    xs, ys = df[x].to_numpy(), df[y].to_numpy()
    out = []
    for _ in range(BOOT):
        idx = np.concatenate([groups[i] for i in rng.integers(0, len(groups), len(groups))])
        out.append(spearman(xs[idx], ys[idx]))
    return float(np.percentile(out, 2.5)), float(np.percentile(out, 97.5))


def ols_r2(X: np.ndarray, y: np.ndarray) -> tuple[float, np.ndarray]:
    X = np.column_stack([np.ones(len(X)), X])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    return float(1 - (y - X @ beta).var() / y.var()), beta


def dummies(s: pd.Series) -> np.ndarray:
    return pd.get_dummies(s, drop_first=True).to_numpy(float)


def load(coils: str, boundaries: str) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    bfiles, cfiles = sorted(glob.glob(boundaries + "/*.parquet")), sorted(glob.glob(coils + "/*.parquet"))
    mcols = [n for n in pq.ParquetFile(bfiles[0]).schema_arrow.names if n.startswith("metrics.") and n not in
             ("metrics.json", "metrics.id")]
    b = pd.concat([pq.read_table(f, columns=["plasma_config_id", "boundary.n_field_periods"] + mcols).to_pandas()
                   for f in bfiles]).drop_duplicates("plasma_config_id")
    names = pq.ParquetFile(cfiles[0]).schema_arrow.names
    keep = [n for n in names if n.startswith("reqs/")] + ["constellaration_boundary_id"]
    keep += [f"{k}_metrics/{m}" for k in ("desc", "regcoil") for m in
             ("normalized_field_error/mean", "normalized_field_error/max", "normalized_coil_to_coil_min_distances/min",
              "normalized_coil_to_plasma_min_distances/min", "normalized_coil_curvatures/max")]
    parts = []
    for f in cfiles:
        t = pq.read_table(f, columns=keep).to_pandas()
        t["split"] = "eval" if "eval" in Path(f).name else "train"
        parts.append(t)
    r = pd.concat(parts, ignore_index=True)
    m = r.merge(b.rename(columns={"plasma_config_id": "constellaration_boundary_id"}), on="constellaration_boundary_id",
                how="left")
    m = m.rename(columns={"constellaration_boundary_id": "bid", "boundary.n_field_periods": "nfp", L: "L"})
    src = {"coilstellaration": {"url": "https://huggingface.co/datasets/proxima-fusion/coilstellaration",
                                "revision": COILS_REV, "licence": "MIT",
                                "files": {"results/" + Path(f).name: sha256(f) for f in cfiles}},
           "constellaration": {"url": "https://huggingface.co/datasets/proxima-fusion/constellaration",
                               "revision": BOUNDARIES_REV, "licence": "MIT",
                               "files": {"data/" + Path(f).name: sha256(f) for f in bfiles}}}
    return m, b, src


def s2_top(records: str, k: int = 5) -> list[dict]:
    """The leading S2 entries on record: their gradient length and number of field periods."""
    if (ROOT / "arena").is_dir():
        sys.path.insert(0, str(ROOT))
    from arena import repo as R

    es = [e for e in R.RecordsRepo(records).entries() if e["meta"]["board"] == "s2-simple-to-build"]
    R.replay(es)
    out = []
    for e in es:
        rc = e["receipt"]
        if rc.get("status") != "accepted":
            continue
        ov = (e.get("rerun_overrides") or {}).get(0)
        score, obj = (ov[2], ov[0]) if ov else (rc.get("score") or 0.0, rc.get("objective"))
        if not score:
            continue
        p = e["payload"]
        p = p[0] if isinstance(p, list) else p
        p = p.get("boundary", p)
        out.append({"id": e["meta"]["id"], "solver": e["meta"]["handle"].removeprefix("hf:"), "score": float(score),
                    "gradient_length": float(obj), "n_field_periods": p.get("n_field_periods")})
    return sorted(out, key=lambda x: -x["score"])[:k]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--coils", required=True)
    ap.add_argument("--boundaries", required=True)
    ap.add_argument("--records", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rng = np.random.default_rng(SEED)
    m, b, src = load(a.coils, a.boundaries)
    assert m["L"].notna().all(), "a coil set's boundary is missing from ConStellaration"

    d = m[m[FE].notna()].copy()
    d["fe"], d["lfe"] = d[FE], np.log10(d[FE])
    d["dcs"] = d["desc_metrics/normalized_coil_to_plasma_min_distances/min"]
    d["dcc"] = d["desc_metrics/normalized_coil_to_coil_min_distances/min"]
    d["kap"] = d["desc_metrics/normalized_coil_curvatures/max"]
    d["rdcs"], d["rdcc"] = d["reqs/normalized_min_coil_plasma_distance"], d["reqs/normalized_min_coil_to_coil_distance"]
    d["rk"], d["nc"] = d["reqs/normalized_max_coil_curvature"], d["reqs/n_coils_per_half_period"]
    d["meets"] = (d.dcs >= d.rdcs * (1 - TOL)) & (d.dcc >= d.rdcc * (1 - TOL)) & (d.kap <= d.rk * (1 + TOL))
    d["good"] = d.meets & (d.fe < GOOD_FE)
    d["Lphys"] = d.L / d.nfp
    bset = m.drop_duplicates("bid")

    lo, hi = boot(d, "L", "fe", rng)
    by_nfp = []
    for k, g in d.groupby("nfp"):
        l2, h2 = boot(g, "L", "fe", rng)
        by_nfp.append({"n_field_periods": int(k), "coil_sets": len(g), "boundaries": int(g.bid.nunique()),
                       "rho": spearman(g.L, g.fe), "lo": l2, "hi": h2,
                       "largest_gradient_length": float(bset[bset.nfp == k].L.max())})

    others = [{"metric": "gradient length (the S2 objective)", "rho": spearman(d.L, d.fe)}]
    for name, col, how in OTHERS:
        x = d[col].abs() if how == "abs" else np.log10(d[col]) if how == "log" else d[col]
        ok = np.isfinite(x)
        others.append({"metric": name, "rho": spearman(x[ok], d.fe[ok])})
    others.sort(key=lambda o: -abs(o["rho"]))

    d["q"] = pd.qcut(d.L, 5, labels=False)
    quint = []
    for q, g in d.groupby("q"):
        far = g[g.rdcs >= 0.9]
        quint.append({"fifth": int(q) + 1, "coil_sets": len(g), "from": float(g.L.min()), "to": float(g.L.max()),
                      "field_error_median_pct": float(g.fe.median() * 100), "under_1pct": float((g.fe < GOOD_FE).mean() * 100),
                      "meets_pct": float(g.meets.mean() * 100), "good_pct": float(g.good.mean() * 100),
                      "far_coil_sets": len(far), "far_under_1pct": float((far.fe < GOOD_FE).mean() * 100)})
    d["dec"] = pd.qcut(d.L, 10, labels=False)
    deciles = [{"tenth": int(q) + 1, "gradient_length_median": float(g.L.median()), "from": float(g.L.min()),
                "to": float(g.L.max()), "q25_pct": float(g.fe.quantile(.25) * 100), "median_pct": float(g.fe.median() * 100),
                "q75_pct": float(g.fe.quantile(.75) * 100), "coil_sets": len(g)} for q, g in d.groupby("dec")]

    def bands(df: pd.DataFrame) -> list[dict]:
        """Field error in bands of the gradient length two units wide, and how fast it falls inside each band."""
        out = []
        for a0, a1 in BANDS:
            g = df[(df.L >= a0) & (df.L < a1)]
            if len(g) < 200:
                continue
            slope = float(np.polyfit(g.L, g.lfe, 1)[0])
            out.append({"band": f"{a0} to {a1}", "from": a0, "to": a1, "coil_sets": len(g), "boundaries": int(g.bid.nunique()),
                        "q25_pct": float(g.fe.quantile(.25) * 100), "median_pct": float(g.fe.median() * 100),
                        "q75_pct": float(g.fe.quantile(.75) * 100), "under_1pct": float((g.fe < GOOD_FE).mean() * 100),
                        "change_per_unit_pct": float((10 ** slope - 1) * 100),
                        "fall_per_unit_pct": float((1 - 10 ** slope) * 100), "rho": spearman(g.L, g.fe)})
        return out

    req = np.column_stack([d.rdcs, d.rdcc, d.rk, dummies(d.nc), dummies(d.nfp), d["reqs/desc_objective_lambda_log10"],
                           dummies(d["reqs/desc_x_scale_mode"]), d["reqs/coil_fourier_order"]])
    r2_req, _ = ols_r2(req, d.lfe.to_numpy())
    r2_both, beta = ols_r2(np.column_stack([req, d.L]), d.lfe.to_numpy())
    r2_l, _ = ols_r2(d[["L"]].to_numpy(), d.lfe.to_numpy())

    # the high end, for three field periods, which every leading S2 entry has
    t3 = d[d.nfp == 3]
    cut = float(t3.L.quantile(0.95))
    top = t3[t3.L >= cut]
    tl, th = boot(top, "L", "fe", rng)
    rest = t3[t3.L < cut]

    # which S2 constraints the boundaries with coil sets satisfy
    cons = [{"constraint": name, "boundaries": int(f(bset).sum())} for name, f in S2]
    all_five = np.logical_and.reduce([f(bset).to_numpy() for _, f in S2])
    but_qi = np.logical_and.reduce([f(bset).to_numpy() for n, f in S2 if "quasi" not in n])

    r = m[m["regcoil_metrics/normalized_field_error/mean"].notna()]
    top_s2 = s2_top(a.records)
    data = {
        "sources": src,
        "samples": len(m), "boundaries": int(m.bid.nunique()),
        "desc_coil_sets": int(m["desc_metrics/normalized_field_error/mean"].notna().sum()),
        "desc_boundaries": int(d.bid.nunique()), "coil_sets_per_boundary_median": float(d.groupby("bid").size().median()),
        "tolerance_pct": TOL * 100, "good_field_error_pct": GOOD_FE * 100,
        "gradient_length": {"min": float(bset.L.min()), "median": float(bset.L.median()), "max": float(bset.L.max())},
        "requirements_independent": {"coil_plasma_distance": float(np.corrcoef(d.L, d.rdcs)[0, 1]),
                                     "coil_coil_distance": float(np.corrcoef(d.L, d.rdcc)[0, 1]),
                                     "curvature": float(np.corrcoef(d.L, d.rk)[0, 1]),
                                     "coils_per_half_period": float(np.corrcoef(d.L, d.nc)[0, 1]),
                                     "largest_size": float(max(abs(np.corrcoef(d.L, d[c])[0, 1])
                                                               for c in ("rdcs", "rdcc", "rk", "nc")))},
        "rho": {"all": spearman(d.L, d.fe), "lo": lo, "hi": hi, "bootstrap_resamples": BOOT,
                "largest_field_error": spearman(d.L, d["desc_metrics/normalized_field_error/max"]),
                "divided_by_field_periods": spearman(d.Lphys, d.fe),
                "train": spearman(d[d.split == "train"].L, d[d.split == "train"].fe),
                "eval": spearman(d[d.split == "eval"].L, d[d.split == "eval"].fe),
                "regcoil": spearman(r.L, r["regcoil_metrics/normalized_field_error/mean"]), "regcoil_coil_sets": len(r),
                "boundary_level": spearman(*zip(*[(g.L.iloc[0], g.lfe.median()) for _, g in d.groupby("bid")]))},
        "by_field_periods": by_nfp, "single_predictors": others,
        "fifths": quint, "tenths": deciles, "bands": bands(d), "bands_three_periods": bands(d[d.nfp == 3]),
        "requirement_ranges": {"coil_plasma_distance_min": float(d.rdcs.min()), "coil_plasma_distance_max": float(d.rdcs.max()),
                               "coil_coil_distance_min": float(d.rdcc.min()), "coil_coil_distance_max": float(d.rdcc.max()),
                               "curvature_min": float(d.rk.min()), "curvature_max": float(d.rk.max()),
                               "coils_per_half_period_min": int(d.nc.min()), "coils_per_half_period_max": int(d.nc.max())},
        "field_error_floor_pct": float(d.fe.quantile(0.05) * 100),
        "meets_pct": float(d.meets.mean() * 100), "good_pct": float(d.good.mean() * 100),
        "good_ratio_top_to_bottom": quint[-1]["good_pct"] / quint[0]["good_pct"],
        "variance": {"requirements_pct": r2_req * 100, "requirements_and_gradient_length_pct": r2_both * 100,
                     "gradient_length_alone_pct": r2_l * 100, "field_error_factor_per_unit": float(10 ** beta[-1])},
        "top_three_periods": {"share_pct": 5, "from": cut, "to": float(top.L.max()), "coil_sets": len(top),
                              "boundaries": int(top.bid.nunique()), "rho": spearman(top.L, top.fe), "lo": tl, "hi": th,
                              "field_error_median_pct": float(top.fe.median() * 100),
                              "rest_field_error_median_pct": float(rest.fe.median() * 100),
                              "rho_rest": spearman(rest.L, rest.fe)},
        "s2": {"constraints": cons, "all_five": int(all_five.sum()), "all_but_residual": int(but_qi.sum()),
               "smallest_residual": float(bset["metrics.qi"].min()), "residual_bound": 1e-4,
               "largest_gradient_length_three_periods": float(bset[bset.nfp == 3].L.max()),
               "largest_gradient_length": float(bset.L.max()),
               "leading": top_s2, "leading_min_gradient_length": min(x["gradient_length"] for x in top_s2),
               "leading_all_three_periods": all(x["n_field_periods"] == 3 for x in top_s2),
               "record_gradient_length": top_s2[0]["gradient_length"],
               "boundaries_three_periods_above_record": int((bset[bset.nfp == 3].L >= top_s2[0]["gradient_length"]).sum())},
    }
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "note_003.json").write_text(json.dumps(data, indent=1, sort_keys=True) + "\n")
    print(json.dumps({"coil_sets": len(d), "rho": round(data["rho"]["all"], 3)}))


if __name__ == "__main__":
    main()
