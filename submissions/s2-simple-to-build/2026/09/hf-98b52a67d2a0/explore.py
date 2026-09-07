# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-98b52a67d2a0 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-98b52a67d2a0")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-98b52a67d2a0","handle":"hf:haikomatt","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.5817924125915462,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0035982844291687,0.03666033890156728,-0.017910702081309612,-0.00034177510738754515,-0.001618886255113896,-1.603476274052702e-05,-2.387866907897012e-06,8.077716663384756e-07,7.340566747432925e-08],[-7.526345469523508e-08,-1.672697194006052e-07,4.750280479193573e-07,-6.021637633017784e-06,0.0009415681543277513,0.005535267236552448,0.005982599663888067,-0.07444186251723106,0.10929947474859006,-0.0006521414369714737,-0.003056636299820325,-0.001491452225293952,-0.0010771732748652183,-8.549547297140127e-06,6.067501196335464e-07,-4.140282842899342e-07,4.4827922789107194e-08],[5.552482390005017e-08,-1.5994249503924284e-07,-1.7158432660568526e-06,-7.570213728108223e-06,-0.00041266571342083656,5.848449817395964e-05,-0.003476446537892088,0.015025053235538433,-0.005847011481562037,-0.0015485283886766512,-0.0006103955936775471,-0.0015022856172084063,-0.00017827350774098904,5.467644890756045e-06,-1.815493783882831e-06,-3.3546512861918955e-08,1.5939648651315026e-07],[-7.387400928363278e-08,-2.782111119272107e-07,-3.910119664389261e-06,-1.5178820815523341e-05,0.0007759392371093233,-0.001607455333412561,-0.001243717019164045,0.0026350172990160167,-0.004119083197282312,0.0007379384881540289,-0.00032089918273115305,-0.00010695059396131901,0.0001251435747500477,-1.3148549476075017e-05,1.6068560674675383e-06,1.223876437123204e-07,-4.822897318395613e-09],[-6.539885261212262e-08,3.254744822463976e-07,-3.302140624688123e-06,8.458753366339768e-06,0.0001762756043554565,-0.00046372979098548584,0.0007569097487204482,-0.0009107582530505375,0.00016191325229827715,0.0008666440436646361,-0.00053898886306711,0.00024115480174860922,-6.957636935277643e-05,4.920174009610125e-07,-1.604802470527275e-06,1.1490397096601661e-07,-4.104776673282838e-08],[2.4868892325444912e-08,-1.4935929808746245e-07,-1.8882682899724352e-06,-5.7744487903896075e-06,-2.331332776927989e-05,3.441354600340447e-05,-2.2190324351607566e-06,2.2001170406600047e-05,-6.7066357681200005e-06,1.715777643717525e-05,-1.6077285054328458e-05,1.8465771056883332e-06,-1.3036737705568556e-05,-1.1966117908699492e-05,-4.272420655734016e-07,-7.044728172056731e-07,2.1651783807448346e-08],[2.0444905727204615e-07,-2.1587094378484664e-07,-5.747877800667832e-06,3.188345542878927e-06,-1.5674312014967656e-06,7.380695762190935e-08,-3.358205179238234e-07,2.846307744560287e-07,4.353403788010279e-06,9.829288143586912e-07,2.1174132384581925e-06,2.8433527371686148e-06,-3.7828407482107143e-06,-6.693835101079203e-07,1.9774509675642504e-06,-6.28262715420139e-07,-1.4099903792405057e-08],[-1.0418591480435421e-07,5.957011208962065e-07,-2.923665586648439e-07,2.647166803293142e-07,6.077632437210444e-07,-2.3487543547270596e-07,1.0715277556230324e-06,-1.621825517912463e-07,-3.272085630133193e-07,4.1063081891387943e-07,7.348882097243667e-07,1.2944208380497118e-07,2.3679929479239156e-08,4.6988692022898364e-07,-3.331807541544943e-07,4.285301709732512e-07,1.0343565126532404e-07],[7.167216313317025e-08,-2.470073986864335e-08,-1.0777281612231565e-07,-1.2374485803099882e-08,3.079394707971275e-08,1.319803467102515e-07,-2.7094326372246626e-09,3.2803054874879423e-08,-2.134502968663153e-07,1.3915318198610167e-07,-9.858445087555091e-08,1.3227897354713786e-07,-1.2020093169136433e-07,3.742790289591628e-08,-1.0519054589468911e-07,-1.040618582444558e-07,-3.407976757143699e-08]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.16560337312844753,0.010818896856938947,-0.0007399592717940556,0.0015631219256956187,-3.970507249480333e-06,-7.952667339305959e-07,-3.852898232538941e-07,1.1875230055208974e-07],[4.2239046564194505e-08,7.210157680533594e-07,-4.809650439578837e-06,1.6563779840312613e-05,-0.00011998688441018862,0.0011220100971528685,0.008818459803356563,-0.06981758663637724,-0.13745382914696874,0.004348860409692952,-0.004050256280152611,0.0028613868669746588,0.00034067227890270993,-4.3340692048720046e-06,2.3967799426644075e-06,-8.225231072889018e-07,-4.752534332197583e-08],[-1.1253732573073467e-07,-7.195422250075517e-07,-6.984309237839133e-07,6.629879173259815e-06,-0.00038980402839476,-0.0004969279178648408,0.0006358499805421381,-0.005710139686516377,-0.012716175204133946,-0.002150328000472195,-0.0014063643546040787,0.0008648838185147784,0.00014571482064476814,1.582095917364371e-05,8.115080691130265e-07,-9.118579569359971e-07,-2.7738939072195274e-07],[6.111257325469222e-08,-4.928108243976563e-08,-5.506134158860426e-06,4.369063969688004e-06,-9.633559930966279e-05,-0.0002048537835488479,-0.004290894412959435,0.002594502268013012,0.0006640444194356075,-0.00035105930243313103,-0.0014306977760192813,0.00021761673491810037,-2.768316730923211e-05,-1.7744987857007523e-06,-1.2024227749131605e-06,-5.505570922372675e-07,-1.1569989054889347e-07],[-3.4780918288133026e-08,3.3426309680177977e-07,-6.029867359903188e-06,5.354074735339291e-07,0.000430312225770398,9.588285322513796e-05,-0.0011336648292531208,0.00017386334999135714,0.0003271529897092232,1.609167847202335e-05,0.0001290604555644834,-3.4389505948346206e-05,2.4959436026961142e-05,-9.376944804018548e-06,3.5673269608716466e-06,-1.076599007893477e-06,7.014793243947751e-09],[-6.070073160318349e-08,2.4814861849952775e-07,3.524441135434328e-06,1.663601382965579e-05,1.577368498168888e-05,-2.979239413688914e-06,2.0059057185065055e-05,1.8658600824054818e-05,-9.459103417189453e-06,1.646661817692891e-05,-3.0060862021873625e-06,8.812744578667021e-07,1.9169291356234734e-05,3.8569999767480635e-06,1.4219960833097896e-06,-7.870760211109307e-08,-1.9102885243202884e-07],[-1.9297433454848773e-07,4.5504429797183526e-07,4.927925977773393e-07,1.1792292591684777e-07,2.5402542575140673e-06,-3.819795879390123e-06,-8.125715054318701e-07,5.189565462657248e-07,-1.6228312397717119e-06,-3.100447694881038e-06,9.940935869029115e-06,-1.3245185152575282e-06,-2.8022545710992127e-07,-1.0194532085735786e-06,4.717773708591544e-07,4.776864042078222e-07,1.0003703343555243e-07],[4.2885709177315086e-08,-3.817561794977311e-07,-8.855000671949633e-07,-1.2688305345819553e-07,-3.7016889785488945e-07,-5.303634912357678e-07,4.990886289694715e-07,-7.967975465939876e-07,4.526184570366408e-07,2.826266716915726e-07,-5.177164384997387e-07,3.450863461940969e-07,1.574002771709659e-07,6.737800845924342e-07,5.337008888622072e-07,5.258349816786423e-07,9.484435228736247e-09],[-9.711683216693646e-08,1.011805267251355e-07,-1.134705202029929e-07,2.548607700153481e-07,-9.193249502752565e-08,-1.1749278581406844e-07,9.655323754265718e-08,2.309468835878227e-07,1.8494921391433403e-07,2.9007261420421948e-08,3.293903264585001e-08,-4.2912771336465883e-08,7.054250465043807e-08,2.1589666222032045e-07,-8.842262668556342e-09,-6.650732547963692e-08,-1.7699345732290835e-07]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
