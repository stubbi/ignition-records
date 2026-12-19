# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-99d03a8a70f1 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-99d03a8a70f1")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-99d03a8a70f1","handle":"hf:L","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.6657492313050313,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.010063642194550753,-0.00769717853056581,-0.0014547151202842967,-0.00027443566854462055,-5.955677461524437e-05,-1.932954934590388e-05,-5.48379077735966e-05],[-1.9266226065190356e-05,-2.644744249094488e-05,0.00029055052120662787,0.0006904420029231669,0.0024348139194506555,0.0036962325888489377,-0.06187357320896133,0.11565070165560941,-0.011253007676203752,-0.006002990934196631,-0.0011931196580164277,-0.000102661347426752,-0.00018014414587412403,-0.0001459078514783138,-6.14543474215216e-05],[2.3810019912321887e-05,4.266418132554317e-06,-0.000461214898152887,-0.000686096489435112,0.0010727926008541483,0.005350388238901257,0.022500534879595805,-0.02063213425715839,0.004787694526734737,-0.003312813254134964,-9.903278951536117e-05,0.00016643196291417082,-3.7315093019261335e-07,-1.4883242471345116e-05,2.409934054788764e-05],[-1.2852520879335298e-05,-2.4960142328619673e-05,0.00012344484837491877,0.00048478344366153977,-0.002247195582115112,-0.003961810715716265,-0.002438935063661861,0.003922502136608488,0.002658133477732015,-0.0011274417579123053,0.0005507816580794614,-0.00015521208805968374,-9.067142452685105e-05,-6.611144966131234e-05,-1.485660016225779e-05],[2.0443567759196537e-05,-4.394140920097707e-06,2.9573386961775116e-05,-0.00030687643359784955,9.247246107768378e-05,0.0006895645492030975,0.0010866350567533066,-0.0006453746805543044,0.0003843423239751562,-0.0003541966760977538,-0.00038825894096512455,-8.664023755540384e-05,5.736056896558718e-05,-1.2330266421583942e-05,1.7432884300121012e-05],[-2.652126590863798e-05,-9.769291816997253e-05,-0.00018635261100819782,-0.00025646933005440205,-0.0002535935106915221,-0.0003187958716783709,0.00010917197879487664,0.0001941100449944787,0.00029524329969604786,-0.00026583941239793094,-3.476752920433004e-05,4.6641979380050355e-05,4.2525614331989905e-05,-6.983131901695548e-06,-1.867170790356871e-05],[-4.525779866346622e-06,-1.9662150018480432e-05,-2.1724544029433885e-05,-8.671747390825073e-05,-1.9663852673580805e-05,0.00021003375139157137,8.839982159032631e-05,0.00022161774870420884,-8.798062560322707e-05,-0.00016740214672208146,4.179551851978206e-05,2.7579107131559783e-05,4.924626632139382e-05,-5.765930005174498e-06,1.7864442520732152e-05],[1.294140725063257e-07,4.618954248526915e-06,-2.1014461082388652e-05,-1.2790571095563971e-05,-5.2239131805498664e-05,-5.139156238940682e-06,-2.8909436675501115e-05,8.495335293308006e-05,9.631011059744947e-08,-1.2798218792929783e-05,6.346304116323784e-05,1.6064795072526094e-05,2.981765642546839e-07,7.467099984925935e-06,-2.9199589684692476e-06]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.09448608076663528,0.009073294944722123,-0.0019310184732001757,-0.0005093291697275801,-0.0004181218091674029,-7.765243709820523e-05,3.321309454033355e-07],[-4.1860684368844996e-05,-0.00015416788659118749,-0.00013172692340257037,-2.4950341711937744e-05,0.00015304147952703183,-0.0022394916572739086,-0.076419610224461,-0.12908172554254344,0.01650597320215463,0.002620858059234371,0.00025075747368627174,-0.00011624639453941976,0.000327384806940792,0.00010667765122463247,1.1480506340577563e-05],[-9.093728079596978e-06,0.00020601337881078556,-0.00016139708234793088,0.00023088238785189404,0.00011431624889283174,0.00413587674815512,0.0064047226763392865,-0.012781227020645646,-0.0001230836915173421,0.0014038752529880244,-0.0007336066187397088,-0.0003275400188705044,2.2011005446599877e-05,-7.598192498972298e-05,-7.700766201861e-05],[-1.122170040480361e-05,-0.00018753240377974818,8.518089058122642e-06,-0.00032156999125477527,0.0005253167880240201,-0.00411214009604274,0.004014765708553761,-0.006230334264447464,0.0005093797708963366,-7.816837657443816e-05,-0.0008542256817753857,2.8193435954568943e-05,6.367978534122978e-05,7.786951291375988e-05,1.5142627014873609e-05],[-7.129629649443374e-05,-3.242433820894294e-05,-0.0002340333384828625,0.00025203858175874583,-0.0002803026604466038,0.0010772447528884976,-0.0006993613668002926,-4.937590880213706e-05,5.869168110945258e-05,0.0002561134209368592,1.3037488091874281e-05,-1.0896577240229612e-05,-0.00012505036581847618,-4.5447600155372265e-05,-3.307499641467332e-05],[-3.703928023328552e-05,-8.003630338132671e-05,0.00014473148215167107,6.127188475496849e-06,0.0001655113154338429,-0.00011035220240072566,9.22665425947566e-05,4.188544986115088e-05,-8.750516332874534e-05,-6.477492376855233e-06,5.742464205529482e-05,6.072052406013256e-05,-6.457446379779442e-05,-1.3341119701975193e-05,-6.726432776552813e-06],[-9.635151512887247e-06,1.5065970483497515e-05,5.713134775474035e-05,5.8854339848111976e-05,8.780798191205001e-05,-0.00011369248515107123,-5.3965256726325436e-05,-5.624412503352527e-05,6.477091208982917e-05,-6.470121541981048e-05,6.57633035032381e-06,1.4758116849095981e-05,2.9652303169792237e-06,-1.552804372022632e-05,-9.940370498294987e-06],[8.955345199073179e-07,1.0637857690336407e-05,-1.836957035193626e-05,3.0623717788732675e-05,-1.7441668861739484e-05,-1.10479522892424e-06,-7.862930367172558e-05,-7.971703219044295e-05,1.4699979885971698e-05,-2.8074755767986377e-05,-2.3694971725624757e-05,2.3793921591115644e-05,-4.396942830522552e-05,7.985269947573393e-06,-9.736919917718394e-06]],"n_field_periods":4,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
