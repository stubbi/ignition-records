# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-dda4c1243fa5 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-dda4c1243fa5")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-dda4c1243fa5","handle":"hf:Bi Tian (Jack) Yuan","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.7055333719859208,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.000000045128034,-0.06038659880284424,-0.0008533324213692758,0.0022110496656735433,-7.16438742546073e-05,0.0006149337936224364,0.00031457267075635773,0.00016243893117179385,7.853942841151386e-07],[5.100998988457308e-07,-7.65808586889828e-06,-0.0010867534177824074,0.00013533097635328142,-0.0030401451952051513,0.0017000091803936368,0.002904449147735966,0.011201441807974674,0.13362638000308147,0.06717588824614616,-0.014283781453525744,6.674470326763819e-05,0.002599375520029188,0.00023051444597662837,-0.00013146857662510103,-9.146000245789667e-05,-1.0698945624087015e-06],[6.245310404229545e-07,-5.1773757107870294e-05,-0.0005306136920893128,0.0009753428838914251,0.00012586118297873794,2.559130686031724e-05,-0.004018382200136341,-0.010919800095164705,-0.008565980479065635,-0.007068668733117634,0.010934672373990713,-0.003473942901033593,-0.0008157958134770439,-0.0016179434086153147,-7.445163190040183e-05,-0.00011584402609200589,2.578121212600373e-07],[-6.937169835024659e-08,-2.1033893491901397e-05,-0.00011743068776507862,0.0009994311660459086,-5.737944246549253e-06,0.002557879501435841,0.00081846949523869,-0.0017246840994042654,0.0028093991194760685,0.001069184897655606,-0.0017030719310387045,0.001599497584921915,0.0011718068150869338,0.0006117514609777125,0.0004324091291122829,0.00015085283530078176,1.1824331539677848e-07],[9.68244030335409e-08,0.00010055645834390695,0.00014835849114435928,7.872055463387694e-06,-0.000999980747553415,-0.00046092377690096947,-0.0008050226375520363,-0.0011298122193408157,-0.0009489096457178754,0.0018903568093844724,0.0015219954064009445,0.00126093928946094,-0.0002695200878641175,9.933439408697371e-05,-0.00033049118792519296,-5.7808060514638405e-05,-6.66343297981195e-09],[-6.683965544860194e-08,2.9065493817978388e-05,1.5069226044761142e-05,0.00019323395421230939,8.090113725442517e-05,6.822189232291873e-05,1.24561346692025e-05,0.0002488098687144895,-0.00024755379074093705,-0.00019173055501297306,-4.1730383691469156e-05,-5.891210053717361e-05,-0.0002671916755571402,0.00017527617731756843,-2.0284084693456185e-05,8.639767978903463e-05,9.903161224293772e-08],[-6.585615188807365e-08,-5.451690153860552e-05,-1.3534025797112504e-05,0.00011879169474905621,7.019865673318691e-05,0.00011577791162694995,-7.117308731134922e-05,-7.63347689994428e-05,-0.00016183375025376271,-0.0003840441944518457,-0.00019887327683061352,-0.00014470650735221095,0.00036740575774651377,1.1224549209289802e-06,-3.5342909577652302e-06,2.466030208312405e-05,-3.737026351719372e-08],[6.041437888873542e-08,2.393072642313414e-05,2.7283641364908122e-05,2.1233235943539542e-05,-5.004957060595781e-05,-4.1730163807604574e-05,2.4743584910740454e-06,4.3255857082441076e-05,-3.2583885060401266e-05,-9.388428671917746e-05,-4.314400911344213e-05,-6.316745355605193e-05,6.293306369544114e-05,-0.00010054139659739944,4.267226362616239e-05,-1.2624710720969058e-05,-4.710645087281421e-09],[6.118200531146376e-09,5.004753144293459e-09,7.03160570167105e-08,-8.986427147263583e-08,1.240244519681235e-07,-3.668822888332122e-07,1.3320935256416168e-07,1.698441325376185e-07,-1.6742364918376576e-07,-3.4942762236650935e-08,4.783239912758858e-07,-1.7302836527562878e-08,-3.34707007755569e-07,1.2116118543021607e-07,-7.721915153860508e-08,1.0084847626436847e-07,5.462820452830588e-08]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.2045016944796423,0.007119112636549467,0.005334152148591027,0.0017166384005546796,0.00017265268520760428,0.0003582920590685026,8.396949901360089e-05,-3.2599188431846716e-07],[3.5831267139222203e-07,6.814217073040817e-06,-0.0005985648233033566,0.0023532442985871047,-0.0032554775561103176,0.00809633582239433,0.0019300392224481208,0.012982935285598693,0.11163809438896656,-0.07917821324967109,0.00905538566575977,-0.0028996010013511387,0.00155683670466017,-0.0014335471972581882,0.0005453871199385428,-8.306411950278449e-05,6.320991446079753e-07],[-2.1167617500131012e-07,-9.767678344519635e-05,-0.00021735090310289916,0.0009650361756142911,-0.0016670074257351816,-0.0009416561090596936,-0.002379569287788826,-0.008075586856643559,0.01342333950779026,-0.0026133835709705,-0.0013954724680114788,-0.0011434095069485597,0.0010115328471445957,-0.0005645655534216077,0.00024710215832977244,1.2266394135970484e-05,3.6513822056775057e-07],[2.543574458309116e-07,4.534317900128233e-05,9.396367822426922e-05,0.0009637745821809604,-0.0005253946108403962,0.0018974953255690649,-0.00196475887469432,-0.001045030028759623,0.0026811883688344436,0.0012134262104224948,0.00017654433387630876,-2.0295106333625737e-05,-0.0002338783715738002,0.00042814956535697023,-4.451278723564792e-06,1.8204232609856355e-05,-3.9122148747199135e-08],[7.483629029768755e-09,-3.994319890713068e-05,-6.192728213806346e-05,-4.674335722761296e-05,-0.0007460408673287865,0.00029308628030231317,-0.0007699247732041704,-0.0012693296147240844,-0.0010601362262038323,0.00023051379473766685,-0.000951158245420452,0.0009762043006902989,-0.0004553455865350774,-8.968518557767494e-05,-9.08441781727355e-05,6.270671278260034e-05,-1.0351161957393681e-07],[4.587559322010774e-08,-8.586724070217584e-06,0.0001059871398961614,9.894228546360507e-05,-4.3656944707465864e-05,-7.434647261304926e-05,0.00030988684985314196,0.0002550034265177968,-0.0010909605553876143,0.00046918451920553646,-0.00024157016713839588,0.0001820011930542661,-0.0002514406622894548,9.460734826481604e-05,7.179158448361567e-05,8.035114627561342e-06,1.0875062027300968e-08],[-8.904609050238274e-08,-3.5145597744174785e-05,1.5319398573318725e-05,3.365321386409234e-05,2.1397970957424812e-05,-0.00013015626121876307,-0.00020762128410542138,0.00018990939827752854,-0.00033960288647614785,-0.00021983542652915839,0.0002420571224960585,4.846847735380882e-05,-0.0001684311495373236,8.200701128984843e-05,-1.9093684407055045e-05,2.358312276015648e-05,-1.394155157976337e-08],[-4.32612020933043e-08,1.653595487190771e-05,-2.74157894496157e-05,1.0976724166934476e-05,-1.5131296240560655e-05,-3.843834080920467e-05,4.724027165593361e-06,7.033542306284677e-05,7.506699566357111e-05,-1.5189953355406143e-05,1.4199165661202418e-05,-8.40617044072611e-05,4.3133697701995437e-05,5.6674425400470844e-05,2.013231899478742e-05,2.9103746104712215e-05,5.5525561963885476e-08],[-2.4931520576455122e-08,1.8527077020507223e-08,8.12488845353569e-08,6.786431710999721e-08,2.9244668289360753e-08,9.684949820190967e-08,-6.371798951699205e-07,1.3293285780510783e-07,9.187892871252658e-08,-2.91429733361649e-07,5.814787849497072e-08,-5.68320081796744e-09,-2.3143541901104416e-07,1.287659350097931e-07,4.313820596298387e-08,6.360216343055291e-08,8.89109755351604e-08]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
