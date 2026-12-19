# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-b13b402c7346 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-b13b402c7346")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-b13b402c7346","handle":"hf:L","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.6368558465437963,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.009706737077930036,-0.007972758665141206,-0.001508856739535556,-0.00031200496142390376,-1.2047234227502611e-05,-1.9789829563519413e-05,-2.5613211481936218e-05],[-2.5723498103889638e-05,-1.1459883707319923e-05,0.00027887608850004454,0.0007110998636933316,0.002488008068395809,0.00392617468658261,-0.06178484999325648,0.11552207635706796,-0.011591137929674346,-0.006093975884362636,-0.0011160227895105996,-0.00012596672616937786,-0.00016135153542822637,-0.00011704140950077164,-3.07679895286536e-05],[5.829114937111467e-06,8.889841283351126e-07,-0.00047771279738012355,-0.0007581385910558887,0.0008540616444049506,0.005253015424911962,0.022626318678685843,-0.020722123141271455,0.004682824817149496,-0.0033142381607929143,2.774414749712296e-05,0.0002244030493223557,1.8990089904538674e-05,-3.9635675230335235e-06,1.1405545841569755e-05],[5.552120316719751e-06,-4.372291230859969e-05,0.00016727580404331423,0.0006062122557530757,-0.002103893078644071,-0.004124662750676582,-0.0025950459479976112,0.0038860391963167797,0.002548923865566953,-0.0011781265497172358,0.0005691925978372525,-0.00014671960780810245,-8.48945082787085e-05,-7.40389170520578e-05,-4.228534521782134e-06],[4.593461149905682e-06,3.544394679621398e-05,7.716376010897268e-05,-0.000287104291189295,0.00012155464763808179,0.0006833143248762711,0.0010115873998140968,-0.0006614270083101823,0.00046501785155469934,-0.0003407111129191258,-0.0003854011617979202,-7.05472017295226e-05,6.805761435765656e-05,2.286105151184727e-06,9.544288639349313e-06],[-9.436375673057521e-06,-8.092504556235931e-05,-0.00017859131548671577,-0.00024130121269445816,-0.00019647706263020476,-0.00036526527181208064,0.00014056785395693308,6.332786740778207e-05,0.00021767405389200994,-0.0001752128680941542,5.414659555711452e-06,6.952703470937215e-05,2.749435259870369e-05,-8.890745733475422e-06,-1.0891686065201922e-05],[2.1487172736102925e-07,-3.3499123813104625e-05,-4.7062953730915475e-06,-7.564264465880227e-05,-8.243000489735845e-06,0.0001330274428465471,4.772793965247891e-05,0.00019054439866699643,-0.00010049237962531022,-0.00012721704714235333,4.365608564714995e-05,-2.373074006029802e-05,3.0358267834716004e-05,9.464260666981272e-06,1.302491900453369e-05],[-2.9315777548807936e-06,1.0490338126143725e-05,-1.6964076256425767e-05,-8.852086510786296e-06,-4.052636107774437e-06,7.5235594568203766e-06,-2.2210296761230524e-05,5.87979578252444e-05,5.826296721941156e-06,-1.1124826146908005e-05,2.0295394566877395e-05,9.482249904202389e-06,1.1676947646842321e-07,5.458522403999697e-06,1.2250866796200791e-07]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.09480196799761674,0.008943104191108569,-0.0017147208879392864,-0.0005368039940270363,-0.00036354917886292454,-8.595771601906514e-05,4.041058943449674e-06],[-1.544433766733434e-05,-0.00014859322642228118,-0.00012792959365481575,-0.0001350916360189414,0.000211225986507198,-0.0024789530185045073,-0.07645630129950243,-0.12929463211173403,0.016382507222015737,0.0027969831598289225,0.00013219759562618628,-9.587167451837117e-05,0.00031879902095539577,6.974050800208646e-05,-7.300150373866148e-07],[-1.6615905333076792e-06,0.00017098392580829747,-0.00016433719652241967,0.0002246374323568812,7.856699225126266e-05,0.004396943957804368,0.006192318515193148,-0.012725838284223736,-1.5837788449783565e-05,0.0013208194611027796,-0.0007793540451022905,-0.0003790805445520377,1.9750326086555472e-05,-4.669115497499641e-05,-4.987646120953667e-05],[1.1340996955768245e-05,-0.00015117492379299475,-5.679575111544073e-06,-0.0002429345658497754,0.0005387458146866882,-0.004183086503208924,0.004158797198466499,-0.006209375813241124,0.0005591489209527455,-7.014748952715612e-05,-0.0009230748605060577,8.55675656565971e-06,4.007520297429221e-05,5.868410590135312e-05,1.061901774799867e-05],[-4.0505416470514785e-05,-4.471015469127972e-05,-0.00018192876843165583,0.00018772558376474354,-0.0002564401701729258,0.0009685577381827085,-0.0006466286939857434,-4.429998615770739e-05,2.84370516502224e-05,0.0002197069127016896,-1.737342799384878e-05,2.0238933932368153e-05,-0.000131927499784213,-3.697946169852447e-05,-2.0535093687569834e-05],[-2.4913658976436454e-05,-7.830705006349402e-05,0.00011958777077079175,1.1451371724565086e-05,0.00015995940448620515,-9.93002452451596e-05,7.550264955199124e-05,-6.252979568079446e-06,-9.800097654292443e-05,-2.239798744242848e-05,4.8971472491677066e-05,9.682820646426021e-05,-5.818260565524615e-05,-3.1001645770998996e-06,-6.289821158723978e-06],[-1.9728720897218123e-06,1.0309004800998236e-05,5.4822516325588985e-05,1.955561072589502e-05,5.52886471295363e-05,-6.247030508204413e-05,-1.8898277675786818e-05,-5.8073041867830035e-05,3.7606940381862494e-05,-9.630095878798383e-05,1.0427729829835118e-05,2.0309250946022905e-05,5.512437897242121e-06,-1.5373430398732516e-05,-8.222041295208992e-06],[-1.299517486336583e-06,1.098656536755046e-05,-1.5815075423647617e-05,1.587242346477112e-05,-8.554214567009422e-06,-1.7149583482732448e-05,-1.8508935822645877e-05,-3.706103318674004e-05,2.6303940179045547e-05,-2.7739112316220946e-05,-2.925986094040617e-05,2.3528440781051215e-05,-2.285495026526819e-05,6.608515048961857e-06,-6.281939549650744e-06]],"n_field_periods":4,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
