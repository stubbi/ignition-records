# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-30e237b79b04 on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-30e237b79b04")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-30e237b79b04","handle":"hf:Bi Tian (Jack) Yuan","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.9804984779145123,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.3293713398392025,-0.01248625512720391,0.00017616154323505789,-0.004499956117922655,-0.0012767009839200277,-0.0007126339086361613,-5.690319439078065e-05,-3.073385528792957e-05],[-1.905887218480606e-05,-3.4513532026615485e-05,-0.0002553411534559708,-0.0005906601473906716,-0.002149560444661512,-0.001403419800413846,0.004437119145552968,-0.06820985150601087,0.238030207458479,0.07269789328515876,-0.04212779352721082,0.0016254552025526186,0.0002222640733603078,0.0008040614062936614,-0.0004702319584464265,3.451353202878331e-05,1.890557844961881e-05],[-1.2696818876609611e-05,-7.602719506979342e-06,-0.00013519240230269017,-0.00043333229904880317,0.000734223970077507,-0.0017876056212437926,0.01402580575539589,-0.009005512842812678,0.016894203869287774,0.02847406546418986,0.0009091320180425422,0.009092286924236062,-0.0023268561911430857,4.744197850762766e-05,-8.557982181448664e-05,5.621941135890818e-06,-1.1489340047930721e-05],[-2.6819437572749474e-07,1.058297054194866e-05,8.054016858644606e-05,0.00024927642322389326,-0.0005911691079933852,0.0010605426077218323,-0.001251182809669063,0.004967547664996267,-0.0031456402022216525,0.007234196731473646,-0.004935993675087738,0.0024193113467747326,-0.001453661749032851,0.00029579766084482254,-0.00015920586297198767,1.269681887703382e-05,1.2336279324500971e-07],[4.108446344545232e-06,-6.504746772973918e-06,5.6968723169452104e-05,-0.00016607955451786472,0.000584187858055649,-0.0004368620743818907,0.0009726101154631703,0.0005688946944628448,-0.00034434994112828574,0.0010737090780514752,-0.00139596797187189,0.0010178302277529634,-0.0010796720587740237,7.871188453964769e-05,-7.412002676303134e-05,6.474978497765495e-06,-3.6635542213616846e-06],[9.999036342104179e-08,-4.670898632952239e-06,6.055105707724662e-05,-3.586721024921551e-05,0.00017941035038105486,-0.00025938613841340667,0.0004514510352795437,-0.00015484002227527632,0.0004447684934013172,-0.0007502291385754346,9.795706215864806e-05,0.0002889291106720819,-4.2651909286415154e-05,0.00010881780990000718,4.434719455573483e-05,3.781552527117873e-06,2.540712436538816e-06],[1.7183275788557712e-06,2.4169215811426996e-06,3.461668805983196e-05,-4.146395802119926e-05,8.351101485389301e-05,5.605522408719894e-05,-7.516492592389369e-06,-0.0003318525736145935,0.0002625834034564367,-0.00023855948204331987,0.000295797660895305,-1.8234907410550117e-05,0.00010881787817984968,6.380526899464752e-05,3.844568571081489e-05,2.3820114713905584e-06,1.601997575151094e-06],[-2.7814030395997998e-08,1.718327578838066e-06,3.347803297619978e-07,4.670898632905607e-06,6.948591770329279e-06,1.2696818876169738e-05,-9.060775302331273e-06,3.4513532030436504e-05,2.493131321029092e-05,3.451353202991679e-05,1.4268117428981669e-05,1.2696818876370143e-05,7.701009929464426e-06,4.6708986328266615e-06,2.8330432292660766e-06,1.4447629891808297e-06,4.666649373169187e-08],[-5.700646835877883e-08,4.024204614887438e-07,-1.581545284010522e-06,-2.8224715431069537e-08,-4.670898632896372e-06,-3.448213400601151e-07,-8.654050676910914e-06,-2.6036710638984134e-06,-3.451353202917495e-05,-2.603671063745706e-06,-1.2696818876553312e-05,-7.701009929312155e-06,-4.670898632856271e-06,-2.6075273503265963e-06,-1.7183275788393322e-06,-1.042218359995417e-06,-6.321373894536505e-07]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.35695295301721425,-0.005290048296653794,-0.00072630405537857,0.00011968076955914513,-0.0012764221450693378,-0.00021101457067511853,-6.297868113917369e-06,2.6603391338580654e-05],[1.5266670204873623e-05,3.451353203232743e-05,-4.23322989162289e-05,0.0007960589587012008,-0.001242067414040101,0.00651319002395351,-0.014553892094806438,-0.06324427644229229,0.23975883099672826,0.021489329895727945,0.03965534958372423,0.001175307397119185,-0.0036110507193147,-0.0004026760159697071,-0.00048716735889900263,-3.4513532030591904e-05,-1.9326708262629275e-05],[1.2696818875228515e-05,2.6036710646893885e-06,0.00028480827747066786,0.0004642966073825344,0.002617793333420515,-0.0002289828698810229,0.024001977055971423,-0.01740717409883398,0.023933331081721708,0.018986535622184962,0.027067750379645907,-0.005680724723008886,-3.976477668898705e-05,-0.00010682897014584011,-0.0002687819078960992,1.760081639001101e-05,8.601890792524401e-06],[7.70100992884308e-06,1.5792063282687112e-06,0.0001794103503512955,-0.00022400045226939966,0.0015107224648837764,1.3975105768486093e-05,0.001622899011805473,0.004652312782163901,-0.0031532550955058656,0.002510791164643696,0.000774706889555767,-0.003907244540424377,0.0016831311172966711,-3.449332114164668e-05,0.00017941035037282195,1.02889702203497e-05,7.165682287274814e-06],[2.557419475118492e-07,5.289847020395358e-06,-2.8857437895911865e-05,-8.549899759163093e-05,0.00045831194783167836,-0.00013638554528174192,0.0013297214973211388,0.0015963634690400923,-6.907538395552804e-05,-0.0009706624883201564,0.00023629345404048606,9.56216855224379e-05,0.00087038984837454,-0.0001250782312082928,0.00010881787816797302,-2.681943757924365e-07,4.284983906249768e-06],[-2.8330432291829975e-06,-3.419294235107085e-07,-6.60013794393869e-05,-8.521481748555391e-05,-0.00017105306566792748,0.00018042408922931019,-0.00041367998117641195,0.00029706343542648466,0.0001700240976784789,-0.00043005564329802524,-0.0001608066862176303,0.00017872319825100265,-0.00012468817122253257,8.44770446433087e-05,-1.8273063056905888e-05,-5.868232431649676e-07,-2.427665350864162e-06],[-1.7183275787965538e-06,-5.776877506511414e-07,-4.0031860211766324e-05,-5.806874687171299e-05,-0.0001088178781791652,2.7963907900893144e-05,-0.00029579766077516103,0.00017275738557069123,-0.0007591689024100931,-0.00038247809841260267,-0.00029579766074903257,0.00010183232704281649,-0.00010881787817786547,2.5176098570553864e-05,-4.003186021083108e-05,-3.523685608153346e-07,-1.5794868794370582e-06],[-8.416695653836805e-08,-1.4447629891598559e-06,-2.3820114713772867e-06,-4.220072053084898e-06,-7.701009928867561e-06,-7.490971219958537e-06,-2.0933515351311113e-05,-2.023504990036793e-05,-5.690319437317804e-05,-3.45135320233318e-05,-2.0933515349458824e-05,-1.0884985178625676e-05,-7.70100992894873e-06,-4.670898632752606e-06,-2.6075273503114933e-06,-1.7183275788137183e-06,-1.0422183599892156e-06],[6.321373894473659e-07,8.834945863194017e-07,1.7183275787960746e-06,4.3629319901067924e-07,4.670898632502289e-06,9.578370561537307e-07,1.269681887396137e-05,2.603671064025346e-06,3.4513532011288843e-05,-9.37321581898639e-07,1.2696818873625517e-05,1.8365406838642294e-07,4.6708986325963355e-06,3.2355370727391464e-07,1.7183275787846564e-06,-3.629616178605829e-08,5.314986010770556e-07]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
