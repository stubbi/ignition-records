# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-a9715966c73a on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-a9715966c73a")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-a9715966c73a","handle":"hf:L","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.6033055770749662,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.03676159032949315,-0.010859361839415752,-0.0053350706643438845,-0.0017295552362686082,-0.0002231759703712543,-0.00015575741463686143],[9.429922955944163e-05,0.00010570824232079025,0.001094167934914058,0.0018946742533952027,0.012559796364136276,-0.06804378417300591,0.10615788187704034,0.0004324246587059851,-0.008377675597529121,-0.0037218776628527065,-9.862855663777459e-05,-0.00019188220315649002,-4.667642081640243e-05],[-7.118833063752307e-05,1.6763635833415469e-06,-0.000507876426181328,0.004652756745183479,-0.0010697220311482636,0.016967810113427635,-0.013366026645833438,0.0020402345614761587,-0.002258739947461663,0.0007960934069495913,-0.0004272522827930751,8.392070723648149e-05,3.421089086946576e-05],[1.2181989189842418e-05,6.210648953953503e-05,0.0004305912460260966,-0.0026641076399847507,-0.003642792831692237,-0.003510355155010694,0.0013826836757155883,0.0011083912429973935,-6.098553520888101e-05,-0.00047481937339651994,-3.887456206444936e-05,-3.5045136505304484e-05,-3.0331274742828037e-06],[5.150165445897267e-06,-6.176540433864997e-08,-0.0007319787837343012,7.014519673838724e-06,-0.00016592603831101435,0.0007341360606876769,-0.0004313268992411889,-0.00013802335555741029,0.00013694135286148367,-2.74618166196419e-05,3.0210275198688973e-06,9.62020136187786e-06,-2.6827265927683055e-05],[-1.939429755276444e-05,7.822164679618723e-05,0.0002262784887903645,0.00010366866215344926,4.36664906202177e-05,0.00019796845041560122,7.965020793666757e-05,0.000224420046669126,-0.00014177003193045247,5.334478967524289e-05,-4.1458399986383345e-05,-1.2339932529102826e-05,8.224905094414758e-06],[1.334522725294333e-05,-4.046467916453904e-05,2.5774188788178007e-05,-3.431517358686915e-06,-1.1077534946059757e-05,2.1639329112522517e-05,8.968886875125657e-06,-1.2136941380407715e-06,4.426591609675554e-05,1.900754333095427e-05,-2.6584912967763175e-05,2.5409145542263747e-05,-1.0236828181413271e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.1602784321449922,0.00632930445185732,-0.0016866452205612534,0.0006081274912137282,-0.0002485874542888904,2.4270011617507086e-05],[8.944359993137628e-05,-0.00044853564877105377,0.000643679860452116,-0.002574022830781531,0.004680113129318307,-0.0681061422196201,-0.13799143484513096,0.01129698645990636,0.007781799461362236,0.0034708520374395753,0.00011256881843649097,0.00041337569616368606,-5.214703809600501e-06],[-5.4353123623349634e-05,0.0002549891368658894,-0.0010459564661360872,0.0005342259107787089,0.004834335538115676,0.004612850506958806,-0.011380711785916273,-0.005112257369758832,0.0005927543979145607,-0.0010621323831718726,-7.133093695923215e-05,-0.00013248345760173303,3.0130530829048144e-06],[-6.245947560951426e-06,2.1845911269145146e-05,0.0005730570366703171,0.002142342876349356,0.0006135754968117125,0.004854085118547629,-0.002420017970557636,0.0007023599064389278,0.0007916396588870674,2.1293389872471123e-06,-0.0001618776550174843,7.711529435147325e-06,1.3160082622169095e-05],[-1.0003011745316576e-05,-0.0001502997536545072,-8.194882296122568e-06,-0.0009247221389480594,0.0004781862550890399,0.0004632518933643355,0.0006699493182819197,7.47100299100125e-05,-2.6705556694091808e-05,0.0001409025499195116,-2.0213722425524575e-05,-1.018785947017493e-05,1.1889316771309002e-05],[-3.5090046923352225e-05,-1.3634504163485091e-05,3.874253989842781e-05,-0.00011352436665913809,4.592402654364026e-05,0.0002493021818800277,-0.00017167088043769594,-9.489617572831167e-05,-7.551485550945597e-05,3.416655566841645e-05,7.664805597155941e-05,1.773156115645749e-05,2.0800626650008244e-06],[3.466706667075895e-05,-1.8337560851514886e-05,-1.1228566932000455e-05,1.8538672667321663e-05,1.3342040109630176e-05,-6.704314572405537e-05,7.039032932182238e-05,9.650690205492744e-06,3.4985590603845036e-05,2.266452874097795e-06,-6.03232891989766e-06,-1.6127108392542744e-05,-9.402974156650317e-06]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
