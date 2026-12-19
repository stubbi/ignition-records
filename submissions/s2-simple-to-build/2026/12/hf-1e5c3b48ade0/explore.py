# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-1e5c3b48ade0 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-1e5c3b48ade0")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-1e5c3b48ade0","handle":"hf:rzq","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.6601924070301063,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.07790836039210446,-0.0073334349686420205,-0.005559474039342311,-0.0018929942296519815,-0.0011760243067333717,-4.471795209059394e-05],[0.00010390834258793324,0.0013732100164216988,0.0031942973143752663,0.006719688030309838,-0.0049846315011024545,-0.08716180546267885,0.12132435361059093,0.0007452914777086992,0.0031174461048390357,-0.0005122600602822609,-0.0005365735591983968,-0.0008820259603381283,-0.0006697584483352308],[-0.0006044171295921533,0.0005091706267007344,-0.003642644714624347,-0.001862344525486913,0.008418528101829382,0.007592752183976734,-0.0028275200754213923,0.0006212413020789513,-0.006634646245408447,-0.003231839720033408,-0.0010058117895359565,-0.00040043474063511495,-0.0003076228985365496],[0.0001485821376274563,-0.00047660477729919684,0.0010339649435055509,-0.0008026487039387776,-0.002563766626842069,-0.0038464264979364495,-0.002203062343106501,-0.0018785393214280491,0.0011527633663045232,-0.00021521767947867216,-3.508399148440378e-05,-0.0002720210837179241,3.8421656311137006e-05],[-0.0005589219288459913,-0.00014954363643907375,-0.0005773185882459813,-0.0010115606929630627,0.0008695766481315217,-0.0002623410699635142,0.000908817897395695,0.0014024227296865338,0.0003709176870100384,0.000658930295407875,0.0001567818338666523,-8.747985969771285e-05,7.188798726250143e-05],[4.60753843966046e-05,0.00023605674449686534,-0.00017979589000933704,0.00012891648745633793,0.0003629314583906002,4.5673018041533804e-05,0.00022403651382688048,9.240099915869065e-05,0.00021834716218338275,-0.00019481361743925953,-6.697091079614807e-05,-0.00012272973879998625,-6.757799215945657e-05],[1.273806479683246e-05,-7.665376483990705e-05,6.390045714454861e-05,-0.00015089575797153754,-0.00010492599766557464,-1.7052492234820174e-05,6.20533776493233e-05,-0.0002319420386350303,-0.00013851843633626708,1.8257056502319413e-05,-2.781038454613713e-05,-2.901204425680685e-05,1.6061132680058517e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.1586776406013725,0.024762464080259252,0.005085274665996446,0.00429738497521774,0.0011256053979886806,8.981057759378271e-05],[-2.8552940185288278e-06,0.0003779435280641324,0.0027428450355699093,0.006031906475185171,0.011388486571633657,-0.07225707790279375,-0.13277455486159603,-0.0034518767217959737,-0.008275775995243397,0.0015289227590533734,0.0010478044956318824,0.0019638217295834147,0.0003479057002260204],[-0.0005686575306645231,-0.0014103821074921545,-0.003112619492006366,-0.005698530446674368,0.0011354478407400535,0.0028698493211788394,-0.004971490011631621,0.007319950626848898,0.0084138661799336,0.0026940524591161775,0.0014545180541466179,0.0007524260076145266,0.00023038811909835354],[0.00024314214406467646,0.0005864158025626376,0.0009571287003928985,0.00020609294841066788,-0.0017250419310594687,-0.0006103824371937069,-0.0017496215437461057,-0.0003770881393117909,-0.0009148877610405591,0.0008928471188506467,0.0002766334253380522,0.0003652142454840427,-8.831584462067495e-05],[-0.00010618943650027368,-0.0005387599185867158,-0.000856011721103287,-0.0006498705257165755,0.0002310670770708773,-0.001156092925289903,0.00021602590205293209,-0.00016976102136876745,-0.0008078185253494819,-0.0007624840746867392,-3.807121092735955e-05,-8.076450107649453e-05,-0.00014667112693352008],[-1.657828079611796e-05,0.00016445441034723142,-0.00012294182890563762,-0.00025066790123001904,0.00041702545799608925,-0.0006871702854066392,0.0002780272085109915,-0.00031508009822860274,-0.00016413813189139018,-7.726132611270199e-05,6.471339794448333e-05,6.861564473288408e-05,-2.0914838856677514e-05],[-6.117520423223061e-05,-3.7386569988379945e-05,-8.167453271829621e-05,-2.2118798930034155e-07,3.596225545731011e-06,-4.6056133777243786e-05,0.000229912229113723,2.6466476130303868e-05,-2.405264433698324e-05,-6.041825691293946e-05,7.414161669702614e-05,1.1064017374850064e-05,1.547959292585313e-05]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
