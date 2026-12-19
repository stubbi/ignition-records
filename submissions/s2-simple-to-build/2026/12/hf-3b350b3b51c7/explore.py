# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-3b350b3b51c7 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-3b350b3b51c7")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-3b350b3b51c7","handle":"hf:jindongdong","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.5968943032837958,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.05643055410582526,-0.01019160924211703,-0.005568277789664835,-0.0010360747558166015,-0.0009111781328459976,5.896298586538393e-05,-2.585969549841672e-05,0.0,0.0,0.0],[0.0,0.0,0.0,-2.663664573166967e-05,-3.0367787427654194e-05,-0.0005209954376140916,-0.001677347076496712,-0.003510467385305326,-0.005535727744581807,0.023247252268954147,0.10722134888787663,-0.08926034582334595,0.005811543313320192,0.0033109848271252436,0.0013463820404314623,0.00041147300009881514,0.00034091839742923303,-1.0589162159696883e-05,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,-1.6684943027445215e-06,-0.00029342739648165276,-0.0005923922676656857,-0.00030186181357585334,-0.002786930487096,0.004186442793717808,-0.003963243105572157,0.014726993708879985,0.004488127899279844,-0.0024082048197431706,-0.00017290211241047907,-0.000269383845659691,1.0733021521207758e-05,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,5.206235766164643e-07,0.00020349800013919013,0.00021576577563962737,-0.0004806534558589924,-0.0010064649253540856,-0.005316374120954598,0.003995976382172577,-0.007312553424000035,0.007360794300582348,-0.004270205475483451,0.0017176859540006927,-8.148851433746562e-05,-1.028268737004762e-06,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.00013173538650639708,0.00027042845834122095,0.0006333174457529565,-0.00030517932385399705,-0.0008574050460480668,-0.0017630417187438558,-0.000760771237076455,-0.0007081544190426878,0.00046373928652068404,-0.0002603695932914919,0.0002480130589505107,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,-3.809330924481052e-05,0.0001969078756213801,-7.358215763788521e-05,-0.0001799404018304026,0.00013878809462964785,-8.482080043759716e-05,3.745637219080442e-05,-0.00021200090278164504,7.45818055009862e-05,2.4839765851876444e-05,-6.353000296264753e-05,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,-6.797388298202322e-06,7.89198713588858e-06,5.828505064641684e-05,3.230503723093661e-05,-0.0002116676673979285,1.0189835039324126e-05,-2.463605506425033e-06,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-1.041107851550025e-05,1.8303967476248126e-05,2.984424946226856e-07,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.20073292883970034,-0.012551928670618738,0.0002701398147716165,-0.0017347119069054887,-0.0003700480661410937,-1.956897709323779e-05,7.750686006338966e-06,0.0,0.0,0.0],[0.0,0.0,0.0,-3.196351487795245e-06,0.00011939239284542897,0.0001399333443568592,0.0008635894162272687,0.0026302039176816137,0.0025091865627939105,-0.008990882216800743,-0.12923812190469375,-0.05083843699882983,0.0018004755196018788,-0.0008894315804929153,-4.5675381993886954e-05,2.723915663563598e-05,3.913862111062594e-05,-1.2729940463787416e-05,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,2.8173911014891972e-05,-8.013136270407374e-06,0.000465395881615791,-0.0007458708616221561,0.0009522126788745186,-0.004837924776562401,-0.006271707669150469,0.00519133584112409,0.0013397846421532328,-0.0031962644348642894,8.749876781601617e-05,-0.00016185269779179712,5.6245299298492234e-05,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,-1.6803103623399112e-05,-7.724071418244579e-05,-0.0004081804518546636,0.00016635709239750954,0.002087925361328444,0.007013682019065373,0.0037930031119788395,0.00801827634556735,-0.0033995558143546187,-0.0011572567506747868,0.0008130557460706615,-0.0005367922714182067,-2.5955708910990506e-05,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,-7.561824730893953e-05,-6.646228513497633e-05,-0.0002728841375197609,0.0008167268057977964,0.0018495824351856178,0.00175068434860552,0.001258052723139658,9.500796301962689e-05,4.7500933179855345e-05,0.0004849684237781231,-4.722507320324851e-06,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,1.098442182171098e-05,-6.925391424961304e-05,-9.839974319804341e-05,0.00048422778070177617,0.00029982934846362074,-0.0001382930898713282,2.1122800172985277e-05,-8.22558443876357e-05,0.000806275459066341,-3.900824651397637e-05,0.00016440188867216304,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.2396575459985453e-05,-4.807950398048542e-06,-8.258515187841942e-05,3.6700312482910144e-05,-0.00012845210526219732,1.983133651728033e-05,2.939902467575219e-06,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-2.8779271107189815e-05,-1.4940181518936806e-06,1.1997527842735965e-05,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
