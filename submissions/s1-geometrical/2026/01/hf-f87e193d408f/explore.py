# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-f87e193d408f on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-f87e193d408f")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-f87e193d408f","handle":"hf:CreativeEngineer","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.0,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.031447307985,-0.0210862798,0.00110204352034,-0.00138394452,0.000158573655,-0.000132513467,0.0],[0.0,7.49482627e-05,-0.00045232645,0.00117411808,0.00692856317244,0.0100343043,-0.086528260652,0.119339822,-0.00055497550397,-0.00117589824,-0.0025068417145800003,-0.00123402199,-0.000354564366,2.80436707e-05,0.0],[0.0,-6.66832729e-05,0.000242401896,-0.000233952729,-0.00047263648593000003,-0.00415864435,0.010469870484,-0.00406399822,-0.0035403858250000002,-0.00161873621,-0.0024874568376,-5.50731579e-05,-1.77885826e-05,6.85818908e-05,0.0],[0.0,9.2470595e-05,-2.19900274e-05,0.000903659591,-0.00244799768332,-0.00117736289,0.0044130600034,-0.00540078514,0.0014908329927,0.000167787549,-8.550318445620001e-05,-3.55339077e-05,-3.0603454e-05,3.21094753e-05,0.0],[0.0,-9.48445494e-05,0.000170448112,-6.61170059e-05,-0.0007952779788240001,0.0010060684,-0.0016233105214,5.53261426e-06,0.001111546107,-0.000549859437,0.000321602038156,-0.000123193589,7.07122544e-05,-1.42890802e-05,0.0],[0.0,8.02760053e-05,-0.000262866722,-0.000240118798,0.000585675616596,-0.000113757139,-0.00041263793611999997,0.000105527387,-0.00013006085523999998,3.69818372e-05,0.00013941372830000002,-0.000104041091,3.4616349e-05,-1.13374446e-05,0.0],[0.0,-5.27947969e-05,5.83611592e-05,7.04956656e-06,-9.917615187899999e-05,2.93947339e-05,-5.8550746966e-05,6.04417208e-05,-4.5475576533000005e-05,2.74167657e-05,-1.2694257911999999e-05,1.15838961e-05,1.06053275e-05,-2.47392241e-06,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.18406788935,0.017248987,-0.00119168454048,0.00214670713,-0.00022258828,0.000218946003,0.0],[0.0,0.000102057205,-7.104909e-05,-0.000257037761,0.0007431813131820001,0.0128834464,-0.070580260763,-0.144485805,-0.0022490838267,-0.00687213578,0.00282895677834,0.000508097647,0.000193500166,-6.36920116e-06,0.0],[0.0,-8.37275346e-05,-0.000148614461,-0.000531513918,0.000677307590848,0.00559704411,-0.00041695916657999996,-0.0186531976,-0.004700958059200001,-0.00120516662,0.000691570520648,-0.000136140046,4.14440733e-05,-2.30203817e-05,0.0],[0.0,5.48843607e-05,-2.99661306e-05,-0.000137853207,-0.00116770348422,-0.0049127444,0.0034282469794,0.00172106681,-0.0018495476227,-0.000834542395,0.000255503470712,-6.59489891e-05,-2.75887452e-05,-6.85685756e-06,0.0],[0.0,-2.48474163e-05,-1.05431283e-05,0.000659707054,-4.6292813898799995e-06,-0.00147134825,7.9361532952e-05,0.000338112326,0.00016482032642,0.000132472122,-0.00011906574407,3.59464198e-06,-5.8944041e-05,2.35957907e-05,0.0],[0.0,5.59710597e-05,-6.58089975e-07,-9.08532924e-05,0.000305692405746,0.000464639699,0.00015398682099000002,5.42455292e-05,-7.1813326434e-05,-7.62753794e-05,-3.6481516093399995e-05,7.37105915e-05,-4.16928434e-05,4.54547272e-06,0.0],[0.0,3.23593392e-05,2.77367683e-05,1.42868761e-05,7.97382891046e-05,-2.85990668e-05,7.6792564824e-05,-6.66107792e-06,1.4550703673e-05,-1.40056586e-06,-7.15933219302e-06,4.53386309e-06,-1.12563161e-05,6.74232938e-07,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
                    "Run `python scripts/reproduce.py " + DATA["submission"]["id"] + "` to compute them.")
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

        Re-verify on your machine (needs the native verifier):
        `pip install constellaration==0.2.6 && python scripts/reproduce.py {DATA['submission']['id']}`
        """
    )
    return


if __name__ == "__main__":
    app.run()
