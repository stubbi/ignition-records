# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-084322ec8150 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-084322ec8150")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-084322ec8150","handle":"hf:L","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.643100243573253,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.009905988448047303,-0.007825449022096073,-0.0014482888173292777,-0.00027661548259192976,-4.492199247186229e-05,-2.6663615138249378e-05,-5.48379077735966e-05],[-1.9266226065190356e-05,-3.0750216724576486e-05,0.0002809020993126369,0.0007332951907785693,0.002507165053630852,0.0038197222284723675,-0.061808840841944476,0.11558648655032384,-0.011411921705115817,-0.006099457447497548,-0.0011483118105542764,-0.00011256669255121763,-0.00015490419125668774,-0.00013993530382896703,-6.14543474215216e-05],[2.3810019912321887e-05,4.266418132554317e-06,-0.00046151256344981645,-0.0007298297491462314,0.0009470444173373772,0.0053166090349917716,0.02258742744490312,-0.020702563677992124,0.004729555313593314,-0.003304923783223186,-2.1612931214397946e-05,0.00020304993660440188,4.312476602423434e-06,-5.768517689814913e-06,2.409934054788764e-05],[-1.2852520879335298e-05,-2.4960142328619673e-05,0.00014466731119241278,0.0005427682795048052,-0.002172798818255118,-0.004055704169095968,-0.0025474275043900238,0.0039231722863414965,0.0026070613798447706,-0.0011753390377248316,0.0005674867475397169,-0.00014074128108952476,-7.296090762604632e-05,-6.611144966131234e-05,-1.485660016225779e-05],[2.0443567759196537e-05,-4.394140920097707e-06,2.7342297679344834e-05,-0.0003008752816807934,0.00012873941835378353,0.0006986880085359898,0.0010278356638201945,-0.0006447288132594282,0.00045771715777059786,-0.0003628773746607089,-0.0004055153548921894,-8.016857152135422e-05,5.49320483443403e-05,-1.2330266421583942e-05,1.7432884300121012e-05],[-2.652126590863798e-05,-9.769291816997253e-05,-0.00018635261100819782,-0.00025171488540768304,-0.00023322470159628273,-0.0003727161298883045,0.00013383388438384847,0.0001392487916986163,0.0002564719885109378,-0.00021849131560690218,-2.7275283258133372e-05,6.82923871063331e-05,4.2525614331989905e-05,-6.983131901695548e-06,-1.867170790356871e-05],[-4.525779866346622e-06,-1.9662150018480432e-05,-2.1724544029433885e-05,-7.588879507269785e-05,9.415428624322139e-06,0.00018332453678146504,8.315743762758714e-05,0.0001974379691489781,-9.637822029530986e-05,-0.00017731176024973327,5.047820908172092e-05,-1.034436998990921e-05,4.924626632139382e-05,-5.765930005174498e-06,1.7864442520732152e-05],[1.294140725063257e-07,4.618954248526915e-06,-2.1014461082388652e-05,-1.2790571095563971e-05,-2.3355465999377292e-05,1.8403523860987778e-05,-4.2380514712772266e-05,9.577237276368121e-05,1.1726864579462672e-05,-1.7196663284532868e-05,4.577660011377201e-05,1.6064795072526094e-05,2.981765642546839e-07,7.467099984925935e-06,-2.9199589684692476e-06]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.0946699996957761,0.009024318047034933,-0.0018356287844190904,-0.0005108292358928922,-0.0003934629096590169,-6.581173563371674e-05,3.321309454033355e-07],[-4.1860684368844996e-05,-0.0001649688151883609,-0.00012120274244312641,-9.58100167694031e-05,0.00019887666886446228,-0.002381057639220454,-0.07640003691737988,-0.12921365812186608,0.016501957298021255,0.0027064282859055886,0.00019211681517891706,-9.772068568706158e-05,0.00033200122893808036,8.754713678910539e-05,1.1480506340577563e-05],[-9.093728079596978e-06,0.00020601337881078556,-0.0001493461415634686,0.00024038783045898739,9.365101882610044e-05,0.004331200633472731,0.0062231142865902134,-0.012753087460843134,-9.911892592150858e-05,0.0013584060340350243,-0.0007586320253875638,-0.0003642071239817667,2.8394917602362542e-05,-5.562193998781587e-05,-7.700766201861e-05],[-1.122170040480361e-05,-0.00018753240377974818,-1.1882263901655112e-06,-0.0003082046472851142,0.0005315010626132978,-0.004164479416575079,0.004110614250178539,-0.0062376284973876695,0.0005201853599130317,-5.329880725402074e-05,-0.0008969768315828735,1.1885874640631943e-05,4.942962126003981e-05,7.786951291375988e-05,1.5142627014873609e-05],[-7.129629649443374e-05,-3.242433820894294e-05,-0.00021672583167611442,0.00022421324924608966,-0.0002760718232476765,0.0010127518477142433,-0.0006873225789580567,-7.453533147822133e-06,3.146438567731962e-05,0.00023171966946411245,-9.641154486582394e-07,7.237904051804189e-06,-0.0001424468080673933,-4.5447600155372265e-05,-3.307499641467332e-05],[-3.703928023328552e-05,-8.003630338132671e-05,0.00014473148215167107,1.9001509138716657e-05,0.00017277869334634055,-7.06768600944045e-05,9.153704328209545e-05,-1.4472960799417816e-06,-7.51734313778095e-05,-1.029117828848166e-05,5.1467585435768874e-05,8.336418759513803e-05,-6.457446379779442e-05,-1.3341119701975193e-05,-6.726432776552813e-06],[-9.635151512887247e-06,1.5065970483497515e-05,5.713134775474035e-05,3.976752475656709e-05,5.8241898258446615e-05,-8.741591929500277e-05,-3.481627923263727e-05,-6.603545892640918e-05,5.8761505180320714e-05,-7.326808198006739e-05,1.461118348981378e-05,2.426033609418455e-05,2.9652303169792237e-06,-1.552804372022632e-05,-9.940370498294987e-06],[8.955345199073179e-07,1.0637857690336407e-05,-1.836957035193626e-05,3.0623717788732675e-05,-2.763019509842595e-05,-1.11700759245641e-05,-5.1519774706965644e-05,-5.524701447606742e-05,2.748981774847206e-05,-2.4787636383776772e-05,-4.779556385960396e-05,2.3793921591115644e-05,-4.396942830522552e-05,7.985269947573393e-06,-9.736919917718394e-06]],"n_field_periods":4,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
