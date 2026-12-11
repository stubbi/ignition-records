"""Ignition technical note 2: on track S2, does the score of a surface depend on the solver resolution?

The submission sets the resolution of the equilibrium: VMEC++ uses max(10, m*) poloidal modes and toroidal modes up
to max(10, n*), where m* and n* are the largest mode numbers with a coefficient above 1e-15 (statement of P1). A
coefficient of 1e-14 beyond the physical modes therefore raises the resolution without changing the surface. This
script scores every accepted S2 entry at resolution 10 and at resolution 14 with the pinned verifier, and the
standing record at every resolution from 10 to 15.

    python analysis/note_002_s2_resolution.py jobs    --repo <records> --dir <work>
    python analysis/note_002_s2_resolution.py run     --dir <work>
    python analysis/note_002_s2_resolution.py collect --repo <records> --dir <work> --out <report>/data

`jobs` writes one verifier request per run to <work>/req. `run` executes them one after another through
arena.eval_worker (the pinned verifier, single-threaded); it can be stopped and started again. One run at
resolution 14 takes three to five minutes on one core and up to 5.3 GB of memory, so do not run two at once on
a small machine. `collect` reads the outputs and writes note_002.json and note_002_runs.json.

Definitions
  physical modes     the largest m and |n| among coefficients of magnitude 1e-9 or more
  resolution-only    a coefficient below 1e-9 that lies beyond the physical modes; its only effect is on m*, n*
  the surface        the submitted boundary with resolution-only coefficients removed; nothing else is changed
  at resolution r    the surface with one coefficient R_{r,r} = 1e-14 added (none for r = 10, the floor)
An entry's recorded numbers are its numbers at its own resolution, so no run is made for that one. Three further
kinds of run check the method: the top three entries exactly as submitted (they must reproduce the records), the
record with a pin of 1e-13 and with only the poloidal or only the toroidal resolution raised, and the entries that
have coefficients below 1e-9 inside their physical modes with those removed as well.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import statistics
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent   # the code repository, when this file is in its analysis/ folder
if (ROOT / "arena").is_dir():
    sys.path.insert(0, str(ROOT))
else:                                             # a copy elsewhere: run it with the code repository on PYTHONPATH
    ROOT = Path(next(p for p in sys.path if p and (Path(p) / "arena").is_dir()))

BOARD = "s2-simple-to-build"
TINY = 1e-9       # below this, and beyond the physical modes, a coefficient only sets the resolution
PIN = 1e-14       # the value used to select a resolution, as in the standing record
FLOOR = 10        # VMEC++ never uses fewer modes than this
SWEEP = (11, 12, 13, 15)   # further resolutions for the standing record (16 needed more than 6 GB)
THRESHOLD = 1e-15  # the verifier's own threshold for a non-zero coefficient


# ------------------------------------------------------------------ boundaries
def _modes(b: dict, threshold: float) -> tuple[int, int]:
    """The largest m, and the largest n as a signed number, with a coefficient above the threshold: constellaration
    0.2.6 takes n with its sign, so a coefficient at n = -14 does not raise the toroidal resolution."""
    n0 = (len(b["r_cos"][0]) - 1) // 2
    mm = nn = 0
    for key in ("r_cos", "z_sin"):
        for m, row in enumerate(b[key]):
            for j, x in enumerate(row):
                if abs(x) > threshold:
                    mm, nn = max(mm, m), max(nn, j - n0)
    return mm, nn


def physical_modes(b: dict) -> tuple[int, int]:
    n0 = (len(b["r_cos"][0]) - 1) // 2
    mm = nn = 0
    for key in ("r_cos", "z_sin"):
        for m, row in enumerate(b[key]):
            for j, x in enumerate(row):
                if abs(x) >= TINY:
                    mm, nn = max(mm, m), max(nn, abs(j - n0))
    return mm, nn


def resolution(b: dict) -> tuple[int, int]:
    """The resolution the verifier uses for this boundary."""
    m, n = _modes(b, THRESHOLD)
    return max(FLOOR, m), max(FLOOR, n)


def resolution_only(b: dict) -> list[tuple[str, int, int, float]]:
    pm, pn = physical_modes(b)
    n0 = (len(b["r_cos"][0]) - 1) // 2
    return [(key, m, j - n0, x) for key in ("r_cos", "z_sin") for m, row in enumerate(b[key])
            for j, x in enumerate(row) if 0 < abs(x) < TINY and (m > pm or abs(j - n0) > pn)]


def selects_resolution(b: dict) -> bool:
    """Whether resolution-only coefficients raise the resolution above what the surface itself needs."""
    return resolution(b) != resolution(surface(b))


def surface(b: dict) -> dict:
    """The boundary without its resolution-only coefficients. Arrays keep their shape."""
    v = copy.deepcopy(b)
    n0 = (len(v["r_cos"][0]) - 1) // 2
    for key, m, n, _ in resolution_only(b):
        v[key][m][n0 + n] = 0.0
    return v


def strip_all(b: dict) -> dict:
    """Every coefficient below 1e-9 removed, also inside the physical modes (used for one robustness check)."""
    v = copy.deepcopy(b)
    for key in ("r_cos", "z_sin"):
        v[key] = [[0.0 if abs(x) < TINY else x for x in row] for row in v[key]]
    return v


def with_pin(b: dict, m: int, n: int, value: float = PIN) -> dict:
    """b with R_{m,n} = value, arrays grown as needed. The entry must be zero before."""
    v = copy.deepcopy(b)
    n0, m0 = (len(v["r_cos"][0]) - 1) // 2, len(v["r_cos"]) - 1
    m1, n1 = max(m0, m), max(n0, n)

    def grow(a):
        out = [[0.0] * (2 * n1 + 1) for _ in range(m1 + 1)]
        for i, row in enumerate(a):
            for j, x in enumerate(row):
                out[i][j - n0 + n1] = x
        return out

    v["r_cos"], v["z_sin"] = grow(v["r_cos"]), grow(v["z_sin"])
    if v["r_cos"][m][n1 + n] != 0.0:
        raise ValueError(f"R[{m}][{n}] is already set")
    v["r_cos"][m][n1 + n] = value
    return v


def at_resolution(b: dict, r: int) -> dict:
    s = surface(b)
    if max(physical_modes(b)) > r:
        raise ValueError("the surface needs more modes than this resolution has")
    return s if r == FLOOR else with_pin(s, r, r)


def _boundary(payload) -> dict:
    b = payload
    if isinstance(b, dict) and "boundaries" in b:
        b = b["boundaries"]
    if isinstance(b, dict) and "boundary" in b:
        b = b["boundary"]
    if isinstance(b, list):
        b = b[0]
    if isinstance(b, str):
        b = json.loads(b)
    return b["boundary"] if "boundary" in b else b


# --------------------------------------------------------------------- records
def entries(repo_path: str) -> list[dict]:
    """Every accepted S2 entry with its official numbers: Ignition's re-run where it completed, else as imported."""
    from arena import repo as R

    rp = R.RecordsRepo(repo_path)
    es = [e for e in rp.entries() if e["meta"]["board"] == BOARD]
    R.replay(es)
    out = []
    for e in es:
        rc, m = e["receipt"], e["meta"]
        if rc.get("status") != "accepted" or m.get("visibility", "public") != "public":
            continue
        ov = (e.get("rerun_overrides") or {}).get(0)
        b = _boundary(e["payload"])
        score = ov[2] if ov else rc.get("score")
        out.append({
            "id": m["id"], "handle": m["handle"], "created": m.get("created_iso") or
            datetime.fromtimestamp(m["created"], timezone.utc).isoformat(timespec="seconds"),
            "source": m.get("source", "arena"), "n_field_periods": b.get("n_field_periods"),
            "official": {"score": float(score or 0.0), "objective": ov[0] if ov else rc.get("objective"),
                         "feasibility": ov[1] if ov else rc.get("feasibility"),
                         "feasible": bool(ov[3]) if ov else float(score or 0.0) > 0.0,
                         "numbers": "pinned re-run" if ov else ("Ignition receipt" if m.get("source") != "hf"
                                                               else "imported")},
            "record": bool(e["derived"]["record"]), "resolution": list(resolution(b)),
            "physical_modes": list(physical_modes(b)),
            "resolution_only": [{"array": k, "m": mm, "n": nn, "value": x} for k, mm, nn, x in resolution_only(b)],
            "below_tiny_inside": sum(0 < abs(x) < TINY for key in ("r_cos", "z_sin") for row in b[key] for x in row)
            - len(resolution_only(b)),
            "smallest_physical": min(abs(x) for key in ("r_cos", "z_sin") for row in b[key] for x in row
                                     if abs(x) >= TINY),
            "_b": b})
    return out


def other_tracks(repo_path: str) -> dict:
    """How many accepted entries on the other two tracks carry a resolution-only coefficient. Not scored here."""
    from arena import repo as R
    from arena.boards import BOARDS

    out = {}
    for e in R.RecordsRepo(repo_path).entries():
        m, rc = e["meta"], e["receipt"]
        if m["board"] == BOARD or rc.get("status") != "accepted" or m.get("visibility", "public") != "public":
            continue
        o = out.setdefault(m["board"], {"accepted": 0, "selecting": 0, "boundaries": 0, "boundaries_selecting": 0})
        bs = e["payload"] if BOARDS[m["board"]].multi else [e["payload"]]
        sel = 0
        for b in bs or []:
            try:
                sel += selects_resolution(_boundary(b))
            except (KeyError, TypeError, IndexError):
                continue
        o["accepted"] += 1
        o["selecting"] += bool(sel)
        o["boundaries"] += len(bs or [])
        o["boundaries_selecting"] += sel
    return out


def standing_record(es: list[dict]) -> dict:
    return max((e for e in es if e["record"]), key=lambda e: e["official"]["score"])


def plan(es: list[dict]) -> dict[str, dict]:
    """Every run of the note: name -> {entry, kind, boundary}."""
    jobs: dict[str, dict] = {}
    for e in es:
        b = e["_b"]
        for r in (FLOOR, 14):
            if max(e["physical_modes"]) > r:
                continue
            if tuple(e["resolution"]) == (r, r):
                continue  # the recorded numbers are the numbers at r
            jobs[f"{e['id']}_r{r}"] = {"entry": e["id"], "kind": "resolution", "resolution": [r, r],
                                       "boundary": at_resolution(b, r)}
    rec = standing_record(es)
    for r in SWEEP:
        jobs[f"{rec['id']}_r{r}"] = {"entry": rec["id"], "kind": "sweep", "resolution": [r, r],
                                     "boundary": at_resolution(rec["_b"], r)}
    s = surface(rec["_b"])
    jobs[f"{rec['id']}_r14pin13"] = {"entry": rec["id"], "kind": "pin size", "resolution": [14, 14],
                                     "boundary": with_pin(s, 14, 14, 1e-13)}
    jobs[f"{rec['id']}_m14n10"] = {"entry": rec["id"], "kind": "direction", "resolution": [14, 10],
                                   "boundary": with_pin(s, 14, 0)}
    jobs[f"{rec['id']}_m10n14"] = {"entry": rec["id"], "kind": "direction", "resolution": [10, 14],
                                   "boundary": with_pin(s, 0, 14)}
    for e in sorted((e for e in es if e["official"]["feasible"]), key=lambda e: -e["official"]["score"])[:3]:
        jobs[f"{e['id']}_asis"] = {"entry": e["id"], "kind": "as submitted", "resolution": e["resolution"],
                                   "boundary": e["_b"]}
    for e in es:
        if e["below_tiny_inside"] and tuple(e["resolution"]) == (FLOOR, FLOOR):
            jobs[f"{e['id']}_r14strip"] = {"entry": e["id"], "kind": "small coefficients removed",
                                           "resolution": [14, 14], "boundary": with_pin(strip_all(e["_b"]), 14, 14)}
    for j in jobs.values():
        assert list(resolution(j["boundary"])) == j["resolution"], "the request does not select the stated resolution"
    return jobs


def request(boundary: dict) -> str:
    return json.dumps({"board": BOARD, "boundaries": [boundary], "fidelity": "official"})


def _sha(text: str) -> str:
    return hashlib.sha256(json.dumps(json.loads(text), sort_keys=True, separators=(",", ":")).encode()).hexdigest()


# ------------------------------------------------------------------- commands
def cmd_jobs(a) -> None:
    work = Path(a.dir)
    (work / "req").mkdir(parents=True, exist_ok=True)
    (work / "out").mkdir(exist_ok=True)
    es = entries(a.repo)
    jobs = plan(es)
    order = {e["id"]: -e["official"]["score"] for e in es}
    names = sorted(jobs, key=lambda n: (jobs[n]["kind"] != "resolution", order[jobs[n]["entry"]], n))
    for n in names:
        (work / "req" / f"{n}.json").write_text(request(jobs[n]["boundary"]))
    (work / "jobs.json").write_text(json.dumps(names, indent=1) + "\n")
    print(json.dumps({"entries": len(es), "runs": len(names)}))


def cmd_run(a) -> None:
    work = Path(a.dir)
    env = dict(os.environ, OMP_NUM_THREADS="1")
    for n in json.loads((work / "jobs.json").read_text()):
        out, lock = work / "out" / f"{n}.json", work / "out" / f"{n}.lock"
        if out.exists():
            continue
        try:
            os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            continue  # another process has it; delete the lock of a run that died to retry it
        t0 = time.time()
        tmp = out.with_suffix(".tmp")
        with open(work / "req" / f"{n}.json") as fi, open(tmp, "w") as fo, open(work / "out" / f"{n}.err", "w") as fe:
            p = subprocess.run([sys.executable, "-m", "arena.eval_worker"], stdin=fi, stdout=fo, stderr=fe, env=env,
                               cwd=ROOT)
        if p.returncode == 0 and tmp.stat().st_size:
            tmp.replace(out)
        else:
            lock.unlink()
        print(f"{n} rc={p.returncode} {time.time() - t0:.0f}s", flush=True)


def _numbers(result: dict) -> dict:
    from arena.boards import BOARDS

    m = result["metrics"]
    v = result["violations"]
    names = [c.name for c in BOARDS[BOARD].constraints]   # the order of constellaration's violation vector
    return {"score": result["score"], "objective": result["objective"], "feasibility": result["feasibility"],
            "feasible": bool(result["feasible"]), "violations": v,
            "binding": names[max(range(len(v)), key=lambda i: v[i])] if len(v) == len(names) else None,
            "log10_qi": __import__("math").log10(m["qi"]) if m.get("qi") else None,
            "edge_magnetic_mirror_ratio": m["edge_magnetic_mirror_ratio"], "max_elongation": m["max_elongation"],
            "aspect_ratio": m["aspect_ratio"],
            "edge_rotational_transform_over_n_field_periods": m["edge_rotational_transform_over_n_field_periods"]}


def kendall_tau(a: list[str], b: list[str]) -> float:
    pos = {k: i for i, k in enumerate(b)}
    items = [k for k in a if k in pos]
    n, s = len(items), 0
    for i in range(n):
        for j in range(i + 1, n):
            s += 1 if pos[items[i]] < pos[items[j]] else -1
    return s / (n * (n - 1) / 2) if n > 1 else 1.0


def _name(h: str) -> str:
    return h.removeprefix("hf:")


def cmd_collect(a) -> None:
    work, outdir = Path(a.dir), Path(a.out)
    es = entries(a.repo)
    jobs = plan(es)
    runs, missing, versions = {}, [], set()
    for n, j in jobs.items():
        req, out = work / "req" / f"{n}.json", work / "out" / f"{n}.json"
        if not out.exists():
            missing.append(n)
            continue
        if _sha(req.read_text()) != _sha(request(j["boundary"])):
            raise SystemExit(f"{n}: the request that was run is not the one this script defines")
        doc = json.loads(out.read_text())
        if not doc.get("ok"):
            err = str(doc.get("error") or "")
            code = err.split("Vmec status code:")[1].split()[0] if "Vmec status code:" in err else None
            runs[n] = {"entry": j["entry"], "kind": j["kind"], "resolution": j["resolution"], "ok": False,
                       "error": err.split("VmecINDATA")[0].strip()[:300], "request_sha256": _sha(req.read_text()),
                       "elapsed_s": doc.get("elapsed_s"),
                       "failure": f"VMEC++ stopped with the error {code}" if code else
                       "VMEC++ did not converge" if "did not converge" in err else "the forward model failed"}
            continue
        versions.add(json.dumps(doc["versions"], sort_keys=True))
        runs[n] = {"entry": j["entry"], "kind": j["kind"], "resolution": j["resolution"], "ok": True,
                   "request_sha256": _sha(req.read_text()), "elapsed_s": doc["elapsed_s"],
                   "result": doc["results"][0]}
    if missing and not a.partial:
        raise SystemExit(f"{len(missing)} runs have no output yet: {', '.join(missing[:6])} ...")
    assert len(versions) == 1, versions

    def at(e: dict, r: int) -> dict | None:
        n = f"{e['id']}_r{r}"
        if n in jobs:
            if n not in runs:
                return None
            return {**_numbers(runs[n]["result"]), "from": "run"} if runs[n]["ok"] else \
                {"score": 0.0, "feasible": False, "from": "run", "failed": runs[n]["failure"]}
        if tuple(e["resolution"]) == (r, r):
            o = e["official"]
            return {"score": o["score"], "objective": o["objective"], "feasibility": o["feasibility"],
                    "feasible": o["feasible"], "from": "recorded"}
        return None

    rec = standing_record(es)
    rows = []
    for e in es:
        r10, r14 = at(e, FLOOR), at(e, 14)
        own = e["resolution"]
        row = {"id": e["id"], "solver": _name(e["handle"]), "date": e["created"][:10], "created": e["created"],
               "n_field_periods": e["n_field_periods"], "own_resolution": own[0] if own[0] == own[1] else own,
               "physical_modes": e["physical_modes"], "selects_resolution": selects_resolution(e["_b"]),
               "official": e["official"]["score"], "official_feasible": e["official"]["feasible"],
               "numbers": e["official"]["numbers"], "record": e["record"], "r10": r10, "r14": r14}
        if r10 and r14:
            row["delta"] = r14["score"] - r10["score"]
            if r10.get("objective") is not None and r14.get("objective") is not None:
                row["delta_objective"] = r14["objective"] - r10["objective"]
        rows.append(row)

    def ranked(key: str) -> list[str]:
        ok = [r for r in rows if r[key] and r[key]["feasible"]]
        return [r["id"] for r in sorted(ok, key=lambda r: (-r[key]["score"], r["created"], r["id"]))]

    official_rank = [r["id"] for r in sorted((r for r in rows if r["official_feasible"]),
                                            key=lambda r: (-r["official"], r["created"], r["id"]))]
    rank10, rank14 = ranked("r10"), ranked("r14")
    for r in rows:
        r["rank_official"] = official_rank.index(r["id"]) + 1 if r["id"] in official_rank else None
        r["rank10"] = rank10.index(r["id"]) + 1 if r["id"] in rank10 else None
        r["rank14"] = rank14.index(r["id"]) + 1 if r["id"] in rank14 else None
    rows.sort(key=lambda r: (r["rank_official"] is None, r["rank_official"] or 0, -(r["r14"] or {}).get("score", 0),
                             r["id"]))

    both = [r for r in rows if r["r10"] and r["r14"]]
    feas_both = [r for r in both if r["r10"]["feasible"] and r["r14"]["feasible"]]
    deltas = [r["delta"] for r in feas_both]
    dobj = [r["delta_objective"] for r in both if "delta_objective" in r]
    lost = [r["id"] for r in both if r["r10"]["feasible"] and not r["r14"]["feasible"]]
    gained = [r["id"] for r in both if not r["r10"]["feasible"] and r["r14"]["feasible"]]
    by_id = {r["id"]: r for r in rows}

    # the record's surface at every resolution tested
    sweep = [{"resolution": FLOOR, **{k: v for k, v in by_id[rec["id"]]["r10"].items() if k != "from"}}]
    for r in SWEEP[:3]:
        n = f"{rec['id']}_r{r}"
        if n in runs and runs[n]["ok"]:
            sweep.append({"resolution": r, **_numbers(runs[n]["result"])})
    sweep.append({"resolution": 14, **{k: v for k, v in by_id[rec["id"]]["r14"].items() if k != "from"}})
    n15 = f"{rec['id']}_r15"
    if n15 in runs and runs[n15]["ok"]:
        sweep.append({"resolution": 15, **_numbers(runs[n15]["result"])})
    sc = [p["score"] for p in sweep]

    # record history as recorded, and as it would be with every entry at one resolution
    def history(key) -> list[dict]:
        best, out = 0.0, []
        for r in sorted(rows, key=lambda r: (r["created"], r["id"])):
            v = key(r)
            if v is not None and v > best + 1e-12:
                best = v
                out.append({"date": r["date"], "id": r["id"], "solver": r["solver"], "score": v})
        return out

    hist10 = history(lambda r: r["r10"]["score"] if r["r10"] and r["r10"]["feasible"] else None)
    hist14 = history(lambda r: r["r14"]["score"] if r["r14"] and r["r14"]["feasible"] else None)

    def top(order: list[str], key: str, k: int = 5) -> list[dict]:
        return [{"rank": i + 1, "id": x, "solver": by_id[x]["solver"], "date": by_id[x]["date"],
                 "selects_resolution": by_id[x]["selects_resolution"], "score": by_id[x][key]["score"]}
                for i, x in enumerate(order[:k])]

    # the entries that do not select a resolution: all are scored at 10 on record
    plain = [r for r in feas_both if not r["selects_resolution"]]
    pd = [r["delta"] for r in plain]
    others = {"n": len(plain), "lower_at_14": sum(x < 0 for x in pd), "higher_at_14": sum(x > 0 for x in pd),
              "median": statistics.median(pd) if pd else None, "min": min(pd) if pd else None,
              "max": max(pd) if pd else None,
              "median_abs": statistics.median(abs(x) for x in pd) if pd else None,
              "max_abs": max(abs(x) for x in pd) if pd else None,
              "feasible_at_10": sum(1 for r in both if not r["selects_resolution"] and r["r10"]["feasible"]),
              "infeasible_at_14": sum(1 for r in both if not r["selects_resolution"] and r["r10"]["feasible"]
                                      and not r["r14"]["feasible"]),
              "no_equilibrium_at_14": sum(1 for r in both if not r["selects_resolution"] and r["r10"]["feasible"]
                                          and r["r14"].get("failed") is not None),
              "violating_at_14": sum(1 for r in both if not r["selects_resolution"] and r["r10"]["feasible"]
                                     and not r["r14"]["feasible"] and r["r14"].get("failed") is None)}
    feas_official = [r for r in rows if r["official_feasible"]]
    top9 = sorted((r["official"] for r in feas_official), reverse=True)[:9]

    robustness = {}
    for tag in ("r14pin13", "m14n10", "m10n14"):
        n = f"{rec['id']}_{tag}"
        if n in runs and runs[n]["ok"]:
            robustness[tag] = {**_numbers(runs[n]["result"]),
                               "difference_from_record": runs[n]["result"]["score"] - rec["official"]["score"],
                               "difference_from_10": runs[n]["result"]["score"] - by_id[rec["id"]]["r10"]["score"]}
    asis = []
    for n, x in runs.items():
        if x["kind"] == "as submitted" and x["ok"]:
            o = by_id[x["entry"]]
            asis.append({"id": x["entry"], "resolution": o["own_resolution"], "recorded": o["official"],
                         "run": x["result"]["score"], "equal": x["result"]["score"] == o["official"]})
    small = []
    for e in es:
        n = f"{e['id']}_r14strip"
        if n in runs and runs[n]["ok"] and by_id[e["id"]]["r14"]:
            s = _numbers(runs[n]["result"])
            small.append({"id": e["id"], "coefficients_removed": e["below_tiny_inside"],
                          "score_kept": by_id[e["id"]]["r14"]["score"], "score_removed": s["score"],
                          "difference": s["score"] - by_id[e["id"]]["r14"]["score"],
                          "feasible_kept": by_id[e["id"]]["r14"]["feasible"], "feasible_removed": s["feasible"]})

    elapsed = [x["elapsed_s"] for x in runs.values() if x.get("elapsed_s")]
    failed = [{"run": n, "entry": x["entry"], "solver": by_id[x["entry"]]["solver"], "resolution": x["resolution"],
               "failure": x["failure"], "seconds": x.get("elapsed_s"),
               "feasible_at_own_resolution": by_id[x["entry"]]["official_feasible"]}
              for n, x in runs.items() if not x["ok"]]
    data = {
        "board": BOARD,
        "verifier": {**json.loads(next(iter(versions))), "entry_point": "arena.eval_worker", "threads": 1},
        "tiny": TINY, "pin": PIN, "floor": FLOOR,
        "accepted": len(rows), "feasible": len(feas_official), "infeasible": len(rows) - len(feas_official),
        "solvers": len({r["solver"] for r in rows}),
        "first_date": min(r["date"] for r in rows), "last_date": max(r["date"] for r in rows),
        "selecting": [{"id": r["id"], "solver": r["solver"], "date": r["date"], "own_resolution": r["own_resolution"],
                       "physical_modes": max(r["physical_modes"]), "rank_official": r["rank_official"],
                       "coefficient": next(e for e in es if e["id"] == r["id"])["resolution_only"][0]["value"],
                       "smallest_physical": next(e for e in es if e["id"] == r["id"])["smallest_physical"],
                       "score10": r["r10"]["score"] if r["r10"] else None,
                       "score14": r["r14"]["score"] if r["r14"] else None, "delta": r.get("delta"),
                       "rank10": r["rank10"], "rank14": r["rank14"]}
                      for r in rows if r["selects_resolution"]],
        "selecting_count": sum(r["selects_resolution"] for r in rows),
        "selecting_gain_min": min(r["delta"] for r in rows if r["selects_resolution"] and "delta" in r),
        "selecting_gain_over_largest_other_change": min(r["delta"] for r in rows if r["selects_resolution"]
                                                        and "delta" in r) / others["max_abs"],
        "at_floor_count": sum(r["own_resolution"] == FLOOR for r in rows),
        "rerun_count": sum(r["numbers"] == "pinned re-run" for r in rows),
        "receipt_count": sum(r["numbers"] == "Ignition receipt" for r in rows),
        "others": others,
        "runs": len(runs), "runs_missing": missing, "runs_without_equilibrium": failed,
        "runs_without_equilibrium_count": len(failed), "run_seconds_median": statistics.median(elapsed),
        "run_seconds_max": max(elapsed), "run_hours_total": sum(elapsed) / 3600,
        "record": {"id": rec["id"], "solver": _name(rec["handle"]), "date": rec["created"][:10],
                   "physical_modes": max(rec["physical_modes"]), "official": rec["official"]["score"],
                   "sweep": sweep, "min": min(sc), "max": max(sc), "spread": max(sc) - min(sc),
                   "argmax": sweep[sc.index(max(sc))]["resolution"], "argmin": sweep[sc.index(min(sc))]["resolution"],
                   "rank10": by_id[rec["id"]]["rank10"], "rank14": by_id[rec["id"]]["rank14"],
                   "better_at_10": (by_id[rec["id"]]["rank10"] or 1) - 1},
        "top9_official_spread": top9[0] - top9[-1],
        "compared": len(both), "feasible_at_both": len(feas_both),
        "feasible_at_10": len(rank10), "feasible_at_14": len(rank14),
        "lost_feasibility_at_14": [{"id": x, "solver": by_id[x]["solver"], "date": by_id[x]["date"],
                                    "score10": by_id[x]["r10"]["score"],
                                    "feasibility14": by_id[x]["r14"].get("feasibility"),
                                    "binding14": by_id[x]["r14"].get("binding"),
                                    "failed14": by_id[x]["r14"].get("failed"),
                                    "rank10": by_id[x]["rank10"]} for x in lost],
        "gained_feasibility_at_14": [{"id": x, "solver": by_id[x]["solver"], "date": by_id[x]["date"],
                                      "score14": by_id[x]["r14"]["score"],
                                      "feasibility10": by_id[x]["r10"].get("feasibility"),
                                      "rank14": by_id[x]["rank14"]} for x in gained],
        "delta": {"n": len(deltas), "higher_at_14": sum(d > 0 for d in deltas), "lower_at_14": sum(d < 0 for d in deltas),
                  "median": statistics.median(deltas), "mean": statistics.fmean(deltas), "min": min(deltas),
                  "max": max(deltas), "median_abs": statistics.median(abs(d) for d in deltas),
                  "max_abs": max(abs(d) for d in deltas)},
        "delta_objective": {"n": len(dobj), "median": statistics.median(dobj), "min": min(dobj), "max": max(dobj)},
        "kendall_tau_10_vs_14": kendall_tau([x for x in rank10 if x in rank14], rank14),
        "kendall_tau_official_vs_10": kendall_tau([x for x in official_rank if x in rank10], rank10),
        "top_official": [{"rank": i + 1, "id": x, "solver": by_id[x]["solver"], "score": by_id[x]["official"]}
                         for i, x in enumerate(official_rank[:5])],
        "top10": top(rank10, "r10"), "top14": top(rank14, "r14"),
        "rank_changes_top10": sum(1 for x in rank10[:10] if x in rank14 and rank14.index(x) != rank10.index(x)),
        "records_as_recorded": sum(r["record"] for r in rows),
        "history10": hist10, "history14": hist14, "records_at_10": len(hist10), "records_at_14": len(hist14),
        "other_tracks": other_tracks(a.repo),
        "robustness": {"record": robustness, "small_coefficients": small,
                       "small_coefficients_largest_effect": max((abs(x["difference"]) for x in small), default=None),
                       "as_submitted": asis,
                       "as_submitted_all_equal": bool(asis) and all(x["equal"] for x in asis)},
        "rows": rows,
    }
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "note_002.json").write_text(json.dumps(data, indent=1, sort_keys=True) + "\n")
    (outdir / "note_002_runs.json").write_text(json.dumps(
        {"about": "Every verifier run of technical note 2: the request's hash and the verifier's output, unedited.",
         "verifier": data["verifier"], "runs": runs}, indent=1, sort_keys=True) + "\n")
    print(json.dumps({"rows": len(rows), "runs": len(runs), "missing": len(missing), "compared": len(both)}))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("jobs")
    p.add_argument("--repo", required=True)
    p.add_argument("--dir", required=True)
    p = sub.add_parser("run")
    p.add_argument("--dir", required=True)
    p = sub.add_parser("collect")
    p.add_argument("--repo", required=True)
    p.add_argument("--dir", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--partial", action="store_true", help="write the data although some runs are missing")
    a = ap.parse_args()
    {"jobs": cmd_jobs, "run": cmd_run, "collect": cmd_collect}[a.cmd](a)


if __name__ == "__main__":
    main()
