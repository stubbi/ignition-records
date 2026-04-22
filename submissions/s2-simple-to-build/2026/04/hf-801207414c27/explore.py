# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-801207414c27 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-801207414c27")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-801207414c27","handle":"hf:RisoLiao","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.6070629961738678,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.005369278459708,0.044058753702130166,-0.017298752435408918,0.00028575395128567027,-0.0017155794187205305,0.00010765892424598803,-0.0001862622059999753,-4.439984227449066e-06],[-1.5175843063463888e-05,4.4439948527179936e-05,-0.00041933291771144754,0.001254726065722003,0.0062542745040918635,0.006534621678610996,-0.07969240873509352,0.10914382460476495,0.0016403326248294631,-0.00013720694340286154,-0.0020425856835967903,-0.0012959319217410558,-0.0003915088031395235,-8.88234455694589e-06,-1.3907201070213535e-05],[7.917907724760723e-06,-0.000115363612173416,0.000199173476972719,-0.00034117330525295893,-0.00031053476724976633,-0.0019728289740472103,0.012562185513819017,-0.0014947605223405713,-0.0017552271184175094,-0.0021858195009043144,-0.0026851020344700553,-0.00023167014131042453,-9.866655040415045e-05,5.897465143460753e-05,8.089721211633932e-06],[-2.1252758087551124e-05,0.0001249214721619205,3.0002677781768012e-05,0.0009759495683188609,-0.0020741041483374016,-0.000796953341874199,0.004022550051987579,-0.005873778556536786,0.001858071965668021,-0.00017490262790461106,0.00030366008821935205,-1.459752361307826e-05,7.611188833301217e-06,1.853061392465119e-05,-3.60230996021265e-05],[8.830307384326267e-06,-0.00012964273842496635,0.00013508136895912733,9.159152469251242e-05,-0.0006295224112514417,0.0010475529817189542,-0.0014307695459215976,0.0002732936056244297,0.0011624420327302348,-0.000603579983689846,0.00030242388009062707,-0.00021423249687802984,3.7283746405954834e-05,-4.473827094994532e-06,-4.028721897929367e-06],[3.8142191001784296e-05,8.784030966738678e-05,-0.00026943450467153247,-0.0002551021000257736,0.0004920731336968899,-0.0001470456156804011,-0.00046366360562052493,0.00012660462796673538,-0.00016328347625204799,3.917092104156715e-05,0.00011878072734348675,-0.00011659510634417596,2.9947914823828405e-05,-5.216803483623585e-06,-2.576866945368798e-09],[-3.25925604620017e-07,-3.554734332221319e-05,5.0149530150999344e-05,-3.391606167102596e-05,-9.994558360253546e-05,1.5625075981112986e-05,-5.606625975554389e-05,8.928928295599824e-05,-6.04587518719766e-05,4.403570950302486e-05,-9.791939276642508e-05,1.4285040907686968e-05,-2.2924696155332764e-05,-3.0072568170199483e-05,-2.3161550831130265e-05],[2.1691350316629467e-06,-4.04318473510157e-05,2.282773551776402e-05,3.726409061391136e-05,1.6586084477970071e-06,3.775786348551876e-05,-2.177442460651445e-05,-3.61815650980844e-05,1.983662298683156e-07,8.361126063994318e-06,1.3359577957265322e-05,7.589402016875976e-06,8.68093744482143e-06,6.26945651512596e-06,-2.7694960413611895e-06]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.16170887147339072,0.014324209762482693,-0.0011215860160182377,0.002434598543119468,-0.00018628859161133385,0.000249427067564533,-1.8939570470234195e-05],[2.848685472978988e-05,0.00015364333519017777,-3.435494719390192e-05,-0.00026078585443535,0.0008120159371457482,0.013189997157388455,-0.06740413453309797,-0.14199821289998177,-0.0019003085856001255,-0.006930251400743803,0.00301474955997134,0.0006177455260875174,0.0001656063384540719,-1.5815348389808864e-05,7.736543990217498e-06],[-1.974166891289454e-05,-3.663042004534233e-05,-0.0001733907071982156,-0.0003930697043879319,0.0002005119952764125,0.004316812112794414,-0.0018537613725992052,-0.01671954144371578,-0.0011036266678283438,-0.0002198008814141066,0.0013072506970220373,-8.715073385967425e-05,3.4565600606424545e-05,-4.081551733192756e-05,-7.462319333400897e-06],[1.0653786458927634e-05,4.538029828857578e-05,-7.967196887688293e-05,-9.355112114672671e-05,-0.0007704468429716857,-0.005430365152070617,0.0031087488006042562,0.0012154856516217684,-0.0008836065624560209,-0.001125897997264743,0.00037669368518221397,-0.00010035617440693,-9.53359928622136e-06,-4.011046848619801e-05,-3.924937840743852e-05],[6.209886913107742e-05,-5.201094129193763e-06,3.775835566080533e-05,0.0007995370500016481,5.7040818406798246e-05,-0.0014520498289875045,0.00012707997468589487,0.0003657768762376296,0.00010753036786111243,4.9244770541551414e-05,-6.643825341715722e-06,-1.6432095045662087e-05,-1.2976416672471943e-05,2.7589032093644968e-05,1.3816308060723572e-05],[4.472458137222335e-06,6.426570565263333e-05,7.755318817878296e-05,-4.3768595143018985e-05,0.000258435367067819,0.0004839363008122939,0.00021276901237692462,4.343481955877303e-05,-3.339219835528226e-05,-5.028772382103302e-05,-3.696393411841726e-05,0.00011550503956942609,-3.767070439731525e-06,6.350230498716775e-06,9.014188874062116e-06],[-4.887285306496972e-06,4.393794602818363e-05,2.8031993314393995e-06,9.552197905441483e-06,3.948279268595087e-05,-3.424105548055593e-05,5.628124190060513e-05,-6.9438222872379e-06,1.2682211683432152e-05,-4.3511157149224525e-06,7.14265508739481e-06,4.327664838692315e-05,5.227415113671159e-05,3.851223776763576e-05,1.534512802302257e-05],[9.011438058899097e-06,6.046025558181396e-06,-4.116438492018447e-06,3.1176584106574124e-05,4.9838794802770805e-05,-4.2575611015613036e-05,3.4020676035152628e-06,3.0441951745454917e-05,1.657053366834677e-05,6.5166928890572625e-06,-1.4389215337906486e-05,2.988361095280336e-05,2.324068010849999e-05,3.743085681470985e-05,1.2440694713236192e-05]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
