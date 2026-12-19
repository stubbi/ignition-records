# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-083ba03ff2ad on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-083ba03ff2ad")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-083ba03ff2ad","handle":"hf:L","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.6410560519237841,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.009833522596324792,-0.0078602750194478,-0.0014674393609758567,-0.0002841494957643157,-4.0994256178767355e-05,-3.148162430541534e-05,-4.8906966820511165e-05],[-2.0021744225054844e-05,-3.563991926578425e-05,0.00027802471066377943,0.0007207900296986835,0.0024961851215165773,0.003852888981726137,-0.06179358970256545,0.11556734072317336,-0.01146611482045379,-0.006094076121117816,-0.0011361542542268324,-0.00010688931625020042,-0.00015780823961231095,-0.00012862719908108758,-5.760442011214128e-05],[1.8731693779924597e-05,7.4010350386204095e-06,-0.00046549529509071734,-0.0007315788712256862,0.0009253058568821182,0.0052930272119623345,0.022588953890865453,-0.02070005660369274,0.004708036968086329,-0.00330337662362094,-1.2079686664367725e-05,0.00020885148291302323,7.312475350060463e-06,-2.5157446264092255e-06,2.1127128742193887e-05],[-6.614191637953e-06,-3.051247221419908e-05,0.00015380978666622506,0.0005513893749809155,-0.0021561531513153253,-0.004066923791244041,-0.0025564150147520336,0.003920130508810181,0.0026001626548290274,-0.0011773472193314298,0.0005647968999571943,-0.00014018317027799068,-7.368649008928598e-05,-6.720243026470062e-05,-1.0203096025584762e-05],[1.918279117157337e-05,7.423701823362487e-07,3.593348644555202e-05,-0.00029252727144684043,0.0001331872417358603,0.0006972621469238491,0.0010239814244073725,-0.0006522219567981227,0.00045647750887983286,-0.00035992173702242993,-0.00040279508820464396,-7.896215850025382e-05,5.833380190095487e-05,-9.08967252946269e-06,1.611674778487093e-05],[-2.3268956990231426e-05,-9.129937794286378e-05,-0.0001811994506918749,-0.0002475550944181103,-0.00022301980596418875,-0.0003682226398210802,0.00013659114098485653,0.00011927929403881034,0.0002503399323058749,-0.00021251614340999836,-1.8456167947898946e-05,6.902397193332837e-05,4.051334414886592e-05,-8.13931425912239e-06,-1.657429707818733e-05],[-2.0178104678700743e-06,-2.215053892665898e-05,-1.5824714478565425e-05,-7.12827714635425e-05,9.392359828801992e-06,0.0001720028796408868,7.737274096246205e-05,0.00019834412767866033,-9.768364068957536e-05,-0.00016574690345339012,5.0451466739909914e-05,-1.1287033085258095e-05,4.3541596177341424e-05,-3.730922167812555e-06,1.7925382954823724e-05],[-1.0090032821099303e-08,6.251266163161452e-06,-1.7216496749568447e-05,-1.4259636235974705e-05,-1.9461392834391656e-05,1.0097536529960764e-05,-3.9629766619253494e-05,8.82138538266018e-05,8.489769844013298e-06,-1.3897688364161625e-05,3.9278923234441776e-05,1.3975894677145483e-05,1.2498560542940104e-06,7.573207507582373e-06,-2.997646319759705e-06]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.0947095041568505,0.009020161063490384,-0.0018020291485957892,-0.0005120054306236943,-0.00038507576850824686,-7.006123693956064e-05,1.0339058639830912e-06],[-3.358237487235315e-05,-0.00015363968172108972,-0.00011910795580584442,-0.0001032548283509329,0.00020713918301698968,-0.0023955639736207906,-0.07640965576849688,-0.12924198946989066,0.01649390684144714,0.002724096299640841,0.0001725042882654601,-9.655941960878422e-05,0.0003233772387873292,7.708077098455613e-05,4.423138450453569e-06],[-8.665344250616746e-06,0.0002032911393136072,-0.00015121059424998633,0.00024402644238472659,9.006144638568298e-05,0.004335140058930976,0.006226917168013226,-0.012764763395153624,-8.293967856427728e-05,0.0013482574778459558,-0.000763317502100286,-0.0003664348111004054,2.8285620658636357e-05,-5.725619399012481e-05,-7.546782292461378e-05],[-8.618980748133e-06,-0.00017893578897287338,4.410420927071788e-07,-0.0002930778842434327,0.0005386170429738208,-0.004161684702075516,0.0041249362324479585,-0.0062310631409623,0.0005315681254673958,-5.909639799856313e-05,-0.0009043303876913723,1.040251773641778e-05,4.850965939826004e-05,7.436506892436739e-05,1.330774762750914e-05],[-6.795586253739114e-05,-3.442872898241556e-05,-0.00021483748294943083,0.00021297932550760437,-0.0002735638871994238,0.0010032936369610427,-0.0006782378249739475,-9.835504722337156e-06,2.9363688454472538e-05,0.00022975466195303073,-5.063783072245301e-06,9.666069668977447e-06,-0.00013940234676684747,-4.401669674393797e-05,-3.135349820821757e-05],[-3.302561060562481e-05,-7.859637771142489e-05,0.00014001198068057646,1.5867635885947385e-05,0.00016724766866409215,-7.518765224103059e-05,8.507036028798677e-05,9.25589911885785e-06,-7.357461669049153e-05,-2.1079036882249946e-05,5.059678358538296e-05,8.849416185554314e-05,-5.936243614094601e-05,-1.4487817250062644e-05,-6.531940039664564e-06],[-9.035119920284444e-06,1.4454018614502888e-05,5.5304233268576626e-05,3.652395695264011e-05,5.08560682329428e-05,-8.942900346967805e-05,-3.574345163047949e-05,-7.12664392676301e-05,5.0975709497373666e-05,-8.323503777405938e-05,1.505359500386614e-05,2.834023319183084e-05,6.828598023695791e-06,-1.5730211453409043e-05,-9.002963653667577e-06],[1.4245531963943912e-06,1.3542224266562772e-05,-1.5670542307293328e-05,2.9357316557577606e-05,-2.3465665423849343e-05,-1.4574342471257087e-05,-4.5270816541081744e-05,-5.2647129090599266e-05,2.9238273427303318e-05,-2.4275465988230903e-05,-4.5687527583784045e-05,2.2826274402572463e-05,-4.071128548970075e-05,7.359036360796218e-06,-9.661800711949018e-06]],"n_field_periods":4,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
