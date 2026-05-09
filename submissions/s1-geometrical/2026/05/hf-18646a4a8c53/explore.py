# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-18646a4a8c53 on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-18646a4a8c53")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-18646a4a8c53","handle":"hf:phanerozoic","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.9717783962836946,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.31776593924083396,-0.004957131811854856,0.0016085614916579141,0.00034615647061791223,1.4429525491878453e-05,0.0003049443831497201,-4.606386490199599e-07,-7.927446098302438e-06],[1.1350081715921498e-05,2.7059097650886746e-06,-7.719549951106763e-06,9.621316946404072e-06,0.00022142680681109744,-0.0020131990300248817,-0.0020001744635846255,-0.05948203806439313,0.23774572479765513,0.07110226814164937,-0.034690730044647775,-0.0012398778713812652,0.004193180446187028,1.3019837429461816e-05,-0.00031181892007207555,-1.5276851226265636e-06,-8.33253632367113e-06],[-1.3980112804088919e-05,-1.12199115489978e-05,8.785144355280216e-06,-8.736755682763505e-06,0.0001528513981495479,-0.0008742445422482003,0.008703899754319249,-0.0061859719245208515,0.01288056160455922,0.025266035958847542,0.006166562466019998,0.006248992746169647,-0.0003217375226593607,3.2429750363448404e-06,-1.1140574979829334e-06,5.473298904389233e-06,-2.875129533447014e-06],[8.414194977887353e-07,1.0420580798260643e-05,-1.0681679201805784e-06,4.7574108937017666e-05,-0.0001920499729717282,0.001851191723484037,-0.0028582071963032035,0.0032585731280885544,-0.003219454939838652,0.0029043072384637046,-0.0057109400820856545,0.0009396077972523084,-0.0002755604768785804,0.00039974472133449935,-1.1489094013329153e-05,-1.040025358271772e-05,7.3362010065359506e-06],[6.041690609133897e-06,-5.9713716052178166e-06,6.79165938969849e-07,-1.514214031237275e-06,-0.00014423176466589856,-7.787938717571917e-05,-4.4289009037704866e-05,-8.56994440428851e-05,-7.863852015071199e-05,-6.198815676485724e-05,-0.0001607874243372193,-0.00015029100682530444,-0.0007498660972272641,1.30059256136496e-06,-5.56431495939993e-08,-4.632594468974686e-07,8.622884800349248e-06],[-4.593019249375048e-06,7.522275246481986e-06,2.569821988739553e-05,-2.1772691610501542e-06,-2.130870727290744e-06,-3.979872585642241e-06,1.0490641767668304e-05,1.5036514819929203e-05,-8.636680688897523e-07,-3.867864644501414e-06,-1.8472246973672736e-05,1.665784680455097e-05,-1.6218367615762615e-05,4.863298221612548e-06,-1.0081591410215262e-05,-8.719326463665321e-06,4.577573748972951e-06],[4.7176375866388874e-06,3.7924011135702323e-06,1.270828247716945e-05,4.6937627474676345e-06,6.405015332847542e-06,1.5043128008385489e-05,3.560498579789528e-06,-1.2502316822929096e-05,-9.529705669449818e-06,1.750107351490266e-05,8.737952760371128e-06,1.0269411507831446e-05,-6.729918446087497e-06,-2.6850917631062004e-06,7.984487450904788e-06,-1.4599422034864028e-05,-1.3965614909257921e-05],[-2.144129004754648e-06,1.3854722163183428e-05,1.2846020829237632e-05,-7.725736151523577e-06,-1.8444114971151056e-06,-1.3840361212788729e-05,-8.698417949270774e-06,-2.2202868950535208e-06,8.1102308441617e-06,8.495923768229482e-07,-5.315925556986591e-06,-1.6644663112859905e-05,-2.1393113317542554e-06,-1.522427002028733e-06,1.5587256201656074e-06,-3.166747442291607e-06,1.0401186267741041e-05],[9.821365213475757e-06,1.0488932251842715e-05,-2.3061662942250634e-06,2.384986390564163e-05,1.4027164344648845e-05,-5.50986891697996e-06,-9.86749876247467e-06,-1.0208057394228723e-05,3.7864593549388143e-06,1.2731473438421466e-05,-1.2566356234085402e-05,-1.066399405530239e-05,-3.977169779031446e-06,-7.86842299329111e-06,-9.307247306845283e-06,1.0059025916290045e-05,1.8112158025034447e-06]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.3639457961520267,-0.01045366498519834,0.000948878224999046,9.856450275337597e-05,-6.243572161526647e-06,6.918695850184639e-07,-3.8565566123688975e-06,1.5489790483296446e-06],[-3.2785011154652176e-06,8.132058169550332e-06,-2.6731651379384555e-06,-9.266250974071433e-06,-0.0002030235343509151,0.0025835072428987624,-0.012704417773613414,-0.05622153823369908,0.24707251122111712,0.012253965869357382,0.034404322366968644,0.00035539641115751354,-0.000278626328858202,-5.346037437317285e-06,-1.3031867936830772e-05,1.0742937111560942e-05,5.058012718120675e-06],[1.0974228314131835e-05,-1.4159050579612028e-05,-1.1571047560743072e-05,-2.4262871830263717e-06,0.0006517094261963913,0.00013051853843550076,0.021316084584949806,-0.009595015355144863,0.023751034180659665,0.018363618990263335,0.03150578160689581,-0.0024018000792764387,-0.0002065973826848089,1.4719089523027327e-05,-1.911036464452606e-05,1.6864318428205556e-05,-5.929751941190702e-06],[-2.051331854540162e-06,7.497488012894769e-06,3.3772245291958454e-06,-8.95435898914644e-06,0.00042050929187052824,-0.0009275439786550957,0.0024991320483160316,0.001853196119515448,0.002558271568562889,-0.0006105097371864758,0.00399328874342922,-0.002124276239483965,0.0006555254928283277,-1.0052572986718993e-05,2.607082622301171e-06,-1.7601963580834486e-06,9.072165236266505e-06],[-2.4134145792474045e-06,-1.3168255884628335e-06,-5.9103160714675685e-06,3.1465724647823613e-06,0.00033780077329667607,0.0003325403894121198,0.00013703641296996844,-1.7749017605011865e-05,0.0005683028926284863,2.421319727644156e-05,-0.00014983686333413384,0.0005461920830107795,0.0002381510833064862,-7.440110852777124e-06,-9.576035303086337e-07,-6.00029043850981e-06,-2.457660591835817e-05],[2.5893300366397235e-05,9.63384984898277e-06,-3.2117612128991337e-06,-3.2895124385030614e-06,4.141007936218412e-06,-5.177076486428324e-06,1.1538842655121921e-05,1.1546172286487596e-07,9.406704913513545e-06,-7.1775814626968485e-06,1.1714431297892838e-05,-1.6951170130280553e-06,1.1667152140371294e-06,2.4079344170265598e-05,5.785336873213251e-06,1.7529366252724845e-05,4.97652387592008e-06],[4.2405465336925515e-07,5.845458230946971e-06,-2.3559315981950287e-07,-4.613899802003282e-06,-4.5633708760618216e-06,1.099797088719326e-05,1.355296984415963e-05,2.034037813771594e-05,-1.0534994196262528e-05,9.621414604695113e-08,-6.578869226259675e-06,-2.687914325376145e-07,-3.829171110405602e-06,1.4668568328428248e-05,2.760835504972962e-06,6.889997526626761e-06,-1.1572772668692995e-05],[-4.747627500322368e-06,1.3299622026993752e-05,8.258048778102337e-06,-2.4884979374898294e-06,-1.7430533394307537e-05,-4.452541763990519e-06,-1.4569266194495588e-06,1.959735701327384e-06,-5.355648423478097e-07,-6.769565262208537e-06,7.596147285242624e-06,2.527595446841245e-07,-7.2611523743635544e-06,-1.4072585250015304e-05,5.0323418828086685e-06,-1.7688491538987081e-06,2.6913966786177837e-06],[-3.6712411921312956e-06,-1.1461438774343147e-05,-5.405707373004955e-07,-1.0924225048959829e-05,3.7565135738964014e-06,2.198115589580832e-05,8.693179613043036e-06,-5.491784603760154e-06,-6.989604137392899e-06,-5.77206041353913e-06,-6.546959233314544e-06,4.498438418234615e-06,4.566578112496615e-06,3.6759888465858584e-06,1.437372648803497e-06,-9.591113492173116e-06,-7.1085780311724775e-06]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
