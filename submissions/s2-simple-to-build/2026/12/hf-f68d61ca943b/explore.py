# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-f68d61ca943b on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-f68d61ca943b")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-f68d61ca943b","handle":"hf:Carbon787","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.3763528164765687,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.0679310472068013,-0.014870584849174666,-0.00696154065170882,-0.00013031313554939805,0.0001576007275668266,-2.2212986408512837e-16],[3.463987030515172e-16,4.8509932315732434e-05,0.0005269974211054203,0.009138663845065625,0.016757556961819523,-0.07433283464852648,0.09962380269439947,0.006401351336039199,-0.015080612857496938,-0.003941996094031787,-0.0003509508583633435,-3.9987198758733405e-05,-1.7021622349466931e-18],[2.427286465711689e-16,-0.0004100779644306376,-0.00028645597185328797,-0.0033101295540831637,-0.0033602871198268104,0.005585248388918967,-0.0055865527679985596,0.000398781559896973,-0.005587237930548307,-0.000612528623504712,0.0002327665418402881,0.00011628368242721344,-1.608853056525838e-17],[5.868417966506429e-18,-0.000406741999726156,0.0004945146410289392,0.0004847325247168066,-0.0022522308778116515,-0.0027635490902109543,-0.0029535234060815794,-0.0004088815813232904,0.0011403083726992003,0.00030519599886392877,0.00014191596655862909,5.748675086662523e-06,-1.930701588244708e-19],[1.432132536098784e-17,0.0006369230999089215,-5.140477894260424e-05,-0.0009619415175841372,0.0016795954595762788,0.000745446344312937,-0.0009501037018704369,0.0008256593807466687,0.00018590046221238335,-3.1078346642508497e-05,8.327245063245314e-06,9.727292954235828e-06,-4.7441286363031346e-17],[1.2301277513239442e-17,-4.989866398480631e-08,0.0002263756246999182,0.0003014727632303302,0.00015224521785024502,0.0008620263672137499,-0.001056832054482279,0.00036349355681286827,-9.306794388545274e-05,-0.00026673204940396735,1.3860569597686074e-05,8.930333018737299e-05,2.896193846795421e-16],[1.1573923538551152e-18,7.940555858969129e-18,1.516365268453248e-18,1.5393590881025679e-21,-4.2745170267330994e-17,-9.787181418733425e-22,9.500457194024691e-18,-7.986722043264284e-21,-4.475844002265672e-21,-7.849526383854121e-21,3.692127901960799e-19,5.940726456061119e-17,-5.601894218918086e-16]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.16213751226327786,-0.0027106255506495007,0.005465242534493392,0.0009068886770484332,-1.56165564772946e-05,1.5316026591195107e-18],[-1.3115693736324042e-16,-0.0003533574712028167,0.0003379244832426591,0.0012282048435907338,-0.002266881050575689,-0.05551340511514081,-0.13921835281548406,-0.01198115887248179,0.0034550329999870908,0.001408259823405455,0.00030113996333541634,1.9855500820474304e-05,6.401669874556089e-17],[7.226812314079786e-18,-8.252687507396284e-05,0.000673721252035349,-0.002566801338463488,0.003114385107678843,0.0011240578406293473,-0.00768167252420215,0.004388647009382721,0.004308409124813429,-0.0007191797836704662,-0.0003229913722527208,-4.763403801250502e-05,4.8320359324132275e-18],[1.118884046112263e-19,-0.00020765476009732285,-0.000751240107354486,0.00011873525872827696,-0.0029202102303083964,0.0015230933419744406,-0.0032525206322431624,-0.0009491595011298789,-0.0002342320254797531,-0.0006873585866229004,-0.0001716135291099032,7.087608873019992e-05,3.081687221460447e-19],[-1.956469556795442e-19,0.00029218026698758076,0.00023249710176842243,0.0006529345859642254,-0.003007631031959035,-0.000978552800174989,-0.0007862131056459302,0.0004694182213116673,0.0010399179272983082,0.0001296112664616806,-0.0003463269136255696,-0.0001439595106657653,5.278828337899431e-19],[4.3676913126755625e-17,-0.00011570091935546263,-6.755826402441724e-05,0.00047468227456162634,-0.0010362784971288221,-0.0006540815664920583,0.0002534989844616992,3.893469035807443e-05,0.00031573129673221874,0.00014639252838907435,2.4311866943145763e-05,1.7306423311675257e-05,6.2223747544724636e-18],[7.18218230111737e-19,-2.3383802414784586e-18,-5.261762050898813e-18,8.502788701524074e-17,-5.547035964653039e-19,-1.1970942108435778e-17,6.3335569277863286e-18,-9.101506661101386e-16,-6.631033409936936e-19,3.735534080527427e-17,2.498507570516487e-19,-9.179806419832798e-19,7.956849100192382e-16]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
