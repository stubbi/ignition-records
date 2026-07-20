# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-22a6806fc394 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-22a6806fc394")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-22a6806fc394","handle":"hf:Elahehkazemi","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.4989012631231347,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.99948775283206,0.030675483738148226,-0.018643482786906796,-0.0032759611588625654,-0.0006587547426754972,-1.4976216529520913e-05],[-1.2118789418151846e-05,0.0005303335158601067,0.003731137446899876,0.00993459888061491,-0.07121369257031178,0.10994655448975864,-0.004237120444433325,-0.006179206055332556,-0.0014753770308607306,-0.000330864287544531,-2.0764240969038207e-05],[1.2587414938330301e-05,-0.0005613684232895462,-0.0012970462592731807,-0.0032839773918205673,0.010906580180742805,-0.00543612625711299,-0.0014189638861943586,-0.003508627123241993,0.001004495211324367,0.00018163807986437013,-1.9229804113512414e-05],[1.3183109411840044e-05,6.637843202282255e-05,-9.190867217970644e-05,-0.003011504374665131,-0.0007517343289797129,-0.0007489803423300461,0.0005115152707591377,0.00019892174399460663,-8.502295075821563e-06,2.3593938429777174e-05,-7.933573815072062e-06],[9.245043253475143e-06,-4.95534035598001e-06,-4.474913759676587e-05,0.0002246835620458777,7.338828672361997e-05,0.0002192335542946216,-0.0002129067522671417,9.40374065371777e-06,-0.0002297033804895792,-1.2739262950656831e-05,-1.3453297004509208e-05],[1.0368681880147298e-05,-3.6631863795396114e-05,-2.8888868553077684e-06,-4.24563433443301e-06,2.6726920207557588e-05,-1.9927108313083262e-05,9.339339988777091e-06,-9.523354427513336e-06,-9.038553362528688e-06,2.308693044571593e-05,2.8876264277969604e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,-0.16916755133734906,0.011476085779956478,-0.0013322623130930878,0.0004317336867008062,-4.1515846494779706e-05],[1.2478342330840324e-05,0.0001529636440312619,-0.0010136708233758026,0.0009109381269251137,-0.07475891814302393,-0.13834470080550595,0.005438999586073011,-4.862556743155872e-05,0.0013573457369623813,0.00025101321840354077,1.700257690297862e-05],[2.6022748512754128e-06,0.00034577512600973383,-0.0007562539966395973,0.002658984077618707,-0.0073329536740426625,-0.004385673030780329,0.0034482511019679,0.0012778369444056655,-0.0013092840005012676,0.00034593931733834584,-3.7625842043699165e-05],[-3.357054507672077e-05,-0.0002408793481079921,-0.0001855396281969905,-0.0009726860799668164,0.0007915746623758477,-0.00018718233510948322,-0.00034724974566838755,-0.0006906416100854334,-0.0005069842447226638,0.00011116196208184457,1.5980412057416992e-05],[3.18591531343849e-05,-9.801232887415567e-05,-0.00013493428167987075,0.0002239304602140387,-0.00011953955586687264,-8.269689103772542e-05,0.00028082596787697205,-5.879606050181555e-05,5.784034263255914e-06,3.7728414222513144e-05,1.5367376642067893e-05],[1.4256934100884564e-05,-1.7484517681150525e-05,-5.584209583728569e-05,-2.5397002581738515e-05,9.288071673103184e-06,-4.9499591596068735e-06,4.128843699386027e-05,-3.443253738195994e-05,1.9991772174796535e-05,-2.9497504460718294e-05,-2.5824583732834702e-05]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
