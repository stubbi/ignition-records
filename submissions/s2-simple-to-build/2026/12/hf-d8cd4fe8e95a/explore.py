# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-d8cd4fe8e95a on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-d8cd4fe8e95a")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-d8cd4fe8e95a","handle":"hf:TangZhenlong-2452090","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.4988184765124011,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,1.0,0.07045598768448949,-0.014478151012260044,-0.00765163166018753,-0.0013174516934517915],[0.0030944410022319645,0.004510354222920252,-0.0072814190456191195,-0.06050252087748454,0.1161606875006969,-0.008214087076772287,2.9073470555776287e-05,-0.0020941212683793686,-0.0018362513565704716],[-0.0025514373633273415,-0.0013749156704920338,0.011009419535427526,0.0026803059565077042,-0.004544098754189478,-0.0011458509454447042,-0.002519931054175181,-0.0007371356482816868,4.77786762432956e-05],[0.0011928032295034038,-0.0030899976600031265,0.004402380581211775,-0.006873361578831643,0.0003446271793374807,-0.0009293789441823185,0.0003078428767790384,-0.0008155259376356044,0.0002638970088481433],[-5.164543080230495e-05,0.0005520221033217781,-0.00022050378128572512,-0.00015269436605790405,-0.000943551744606112,0.0011955851970667098,9.05537449508617e-05,-0.0002636707856396884,0.00018910186485922073]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,-0.20021324528046905,0.009558106467589656,0.003119359936301592,0.00015366437646360906],[0.0005305319665534704,0.002869488397662594,-0.005023019097362149,-0.06326408943603798,-0.11931937598452592,0.0008661895446695009,-0.001676918075556148,0.0028688848461200143,0.0008926791435664157],[-0.001516342726368707,-0.0009152742292250272,0.006809123800204584,0.005241567046231349,-0.00475309448300359,-0.0035080711344432905,0.00358749749176659,-0.0003133585191575031,-5.3037433492992276e-05],[-0.0011355447257644488,-0.004482839031511602,0.0009065946733336314,0.009962911353596171,0.002291644957349956,0.0017204838339640494,0.0025538652646710557,0.0006405461237037578,-0.0003245083958579124],[-0.00037788557922257155,0.00021821026733279242,-0.0010230757220622178,0.0008153609921096668,-0.00025931443034071154,-0.00038145150866413137,0.00046335681491817596,2.463452803947566e-05,-0.0003346792014050033]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
    if DATA["boundaries"] is None:
        # Large submission: read the payload stored next to this notebook
        # (works locally and in molab/WASM, where repo files are served alongside).
        _loc = mo.notebook_location()
        try:
            _raw = json.loads((_loc / "submission.json").read_text())
        except Exception:
            from pyodide.http import open_url

            _raw = json.load(open_url(str(_loc / "submission.json")))
        DATA["boundaries"] = _raw if isinstance(_raw, list) else [_raw]
    return (DATA,)


@app.cell(hide_code=True)
def _(DATA, mo):
    _s = DATA["submission"]
    _score = "n/a" if _s.get("score") is None else f"{_s['score']:.10g}"
    mo.md(
        f"""
        # {_s['id']} on {DATA['board']['title']}

        **Solver** {_s['handle']} &nbsp; **Agent** {_s.get('agent') or 'n/a'} &nbsp; **Model** {_s.get('model') or 'n/a'}
        &nbsp; **Verdict** {_s['status']} &nbsp; **Score** {_score}

        {_s.get('reason') or ''}

        Board objective: {DATA['board']['score']}
        """
    )
    return


@app.cell
def _(np):
    def surface(b, theta, phi):
        """R, Z of a SurfaceRZFourier boundary on a (theta, phi) grid."""
        rc, zs = np.asarray(b["r_cos"]), np.asarray(b["z_sin"])
        nfp, n0 = b["n_field_periods"], (rc.shape[1] - 1) // 2
        R = np.zeros(np.broadcast(theta, phi).shape)
        Z = np.zeros_like(R)
        for m in range(rc.shape[0]):
            for j in range(rc.shape[1]):
                a = m * theta - (j - n0) * nfp * phi
                R = R + rc[m, j] * np.cos(a)
                Z = Z + zs[m, j] * np.sin(a)
        return R, Z
    return (surface,)


@app.cell
def _(DATA, mo):
    _n = len(DATA["boundaries"])
    pick = mo.ui.slider(0, max(_n - 1, 1), value=0, label=f"Boundary (of {_n})", disabled=_n == 1)
    phi = mo.ui.slider(0.0, 1.0, step=0.01, value=0.0, label="Toroidal angle, fraction of one field period")
    mo.hstack([pick, phi], justify="start")
    return phi, pick


@app.cell
def _(DATA, np, phi, pick, plt, surface):
    b = DATA["boundaries"][pick.value]
    _nfp = b["n_field_periods"]
    _th = np.linspace(0, 2 * np.pi, 361)
    _fig, _ax = plt.subplots(figsize=(6, 5))
    for _f, _c in zip([0, 0.25, 0.5, 0.75], ["#3B0F70", "#8C2981", "#DE4968", "#F7894A"]):
        _R, _Z = surface(b, _th, _f * 2 * np.pi / _nfp)
        _ax.plot(_R, _Z, color=_c, lw=1.4, label=f"{_f:g} period")
    _R, _Z = surface(b, _th, phi.value * 2 * np.pi / _nfp)
    _ax.fill(_R, _Z, color="#CF2E6B", alpha=0.12)
    _ax.plot(_R, _Z, color="#CF2E6B", lw=2.4, label="selected")
    _ax.set_aspect("equal")
    _ax.set_xlabel("R [m]")
    _ax.set_ylabel("Z [m]")
    _ax.legend(fontsize=8, loc="upper right")
    _ax.set_title(f"Cross-sections, nfp = {_nfp}")
    _fig
    return (b,)


@app.cell
def _(b, np, plt, surface):
    _th, _ph = np.meshgrid(np.linspace(0, 2 * np.pi, 64), np.linspace(0, 2 * np.pi, 160))
    _R, _Z = surface(b, _th, _ph)
    _X, _Y = _R * np.cos(_ph), _R * np.sin(_ph)
    _fig = plt.figure(figsize=(7, 5))
    _ax = _fig.add_subplot(projection="3d")
    _ax.plot_surface(_X, _Y, _Z, facecolors=plt.cm.magma((_Z - _Z.min()) / (np.ptp(_Z) + 1e-12)),
                     rstride=2, cstride=2, linewidth=0, antialiased=False, shade=False)
    _ax.set_box_aspect((np.ptp(_X), np.ptp(_Y), np.ptp(_Z)))
    _ax.set_axis_off()
    _ax.set_title("Plasma boundary, full torus")
    _fig
    return


@app.cell
def _(b, mo, np, surface):
    # Geometry recomputed live from the coefficients (approximate; the verifier's
    # numbers below are authoritative).
    _th = np.linspace(0, 2 * np.pi, 721)
    _areas = []
    for _f in np.linspace(0, 1, 16, endpoint=False):
        _R, _Z = surface(b, _th, _f * 2 * np.pi / b["n_field_periods"])
        _areas.append(0.5 * abs(np.sum(_R[:-1] * _Z[1:] - _R[1:] * _Z[:-1])))
    _r = float(np.sqrt(np.mean(_areas) / np.pi))
    _R0 = float(np.asarray(b["r_cos"])[0][(len(b["r_cos"][0]) - 1) // 2])
    mo.md(f"Live geometry (approximate): major radius {_R0:.4f} m, effective minor radius "
          f"{_r:.4f} m, aspect ratio {_R0 / _r:.4f}.")
    return


@app.cell
def _(DATA, mo, pick):
    res = DATA["results"][pick.value] if DATA["results"] else None
    if res is None:
        _out = mo.md("No per-boundary metrics stored for this entry (imported history). "
                    "From a checkout of the Ignition code, run `python -m harness.cs reproduce "
                    + DATA["submission"]["id"] + "` to compute them.")
    else:
        _rows = [{"metric": k, "value": v} for k, v in res["metrics"].items()]
        _out = mo.vstack([mo.md("### Verified metrics (constellaration 0.2.6, high fidelity)"),
                          mo.ui.table(_rows, selection=None, page_size=20)])
    _out
    return (res,)


@app.cell
def _(DATA, plt, res):
    _fig = None
    if res is not None:
        _names = [c["name"] for c in DATA["board"]["constraints"]]
        _v = res["violations"]
        _fig, _ax = plt.subplots(figsize=(7, 0.5 + 0.45 * len(_v)))
        _tol = DATA["board"]["tolerance"]
        _ax.barh(_names, _v, color=["#0E7C7B" if x <= 0 else ("#B26A00" if x <= _tol else "#CF2E6B") for x in _v])
        _ax.axvline(_tol, color="#CF2E6B", ls="--", lw=1)
        _ax.axvline(0, color="#13203A", lw=0.8)
        _ax.set_xlabel("normalized violation (<= tolerance is feasible; < 0 is slack)")
        _ax.invert_yaxis()
        _ax.set_title("Constraint activity")
    _fig
    return


@app.cell
def _(DATA, plt):
    _fig = None
    if DATA.get("front"):
        _fig, _ax = plt.subplots(figsize=(7, 4.5))
        _fr = sorted(DATA["front"], key=lambda p: p[1])
        _ax.step([p[1] for p in _fr], [-p[0] for p in _fr], where="post", color="#13203A", lw=1.2,
                 label="community front")
        _mine = [r["point"] for r in DATA["results"] if r and r.get("feasible")]
        if _mine:
            _ax.scatter([p[1] for p in _mine], [-p[0] for p in _mine], color="#CF2E6B", s=18, zorder=3,
                        label="this submission")
        _ax.set_xlabel("aspect ratio")
        _ax.set_ylabel("min normalized gradient scale length")
        _ax.legend()
        _ax.set_title("Pareto front (reference point: aspect 20, L 1)")
    _fig
    return


@app.cell(hide_code=True)
def _(DATA, mo):
    _rc = DATA["submission"].get("receipt") or {}
    mo.md(
        f"""
        ### Verification receipt

        - payload sha256: `{_rc.get('payload_sha256', 'n/a')}`
        - results sha256: `{_rc.get('results_sha256', 'n/a')}`
        - verifier: `{_rc.get('verifier', 'n/a')}`
        - second run: `{_rc.get('second_run')}`

        Re-run the verifier on your machine, from a checkout of the Ignition code:
        `python -m harness.cs reproduce {DATA['submission']['id']}`
        """
    )
    return


if __name__ == "__main__":
    app.run()
