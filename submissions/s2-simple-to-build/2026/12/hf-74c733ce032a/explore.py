# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-74c733ce032a on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-74c733ce032a")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-74c733ce032a","handle":"hf:alexanderrrrrrr","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.6970832667976866,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.0721605373710293,-0.013862141764205985,-0.002357634451612363,-0.0023168180983800476,-0.0008695923360472072,-1.9156020903622472e-05,-0.00011966848010054407,2.739850836852399e-05,-1.3041145497660184e-06,1.5340520724284515e-05],[-3.9086011907675775e-06,-4.1573842252319744e-05,-2.053145213370378e-05,-0.0001692263528692107,-0.00030420446364892495,-0.0009989620558344312,-0.0010573505530417076,-0.0021185564092068574,0.0007246830805949329,0.004592200598944719,0.11654554972730484,-0.0795814940759074,-0.0019400275560073077,0.0014474609224590991,0.002083978704574347,0.000965483189908408,0.0005379447665172774,0.00024045613780474396,2.4328240414491054e-05,4.689240805911148e-05,8.095143093468353e-06],[-3.364709728655715e-06,-2.3041044943912834e-05,-3.283127450023584e-05,-9.655414810683505e-05,-0.00027526805909990336,-0.0003458967275094442,-0.0013332600327920206,-0.0015383565734265858,-4.2793603874212965e-05,-0.0014604365420702184,-0.004910848676691729,0.012488979128756045,0.015185621141547949,-0.0027101528052879934,-0.0006887009728974114,-0.00016774638691471362,8.243295469796687e-05,-4.874899725934589e-05,3.875667022798061e-06,-6.228592983023931e-06,-5.434849858269194e-06],[6.009733095048098e-07,6.464482086977046e-07,1.8831115140350914e-05,1.2656001366543249e-05,3.73594799325855e-05,-0.00015413863808059968,-0.0007059745149404483,9.013251343624771e-05,9.228015755288513e-05,0.00098637391855096,-0.0014534173195586766,-0.0074814478507217895,0.0031196629421140418,-0.0001134582169091711,0.0002669153146840954,0.0004668772046577933,4.627084030732526e-05,1.9747336620272654e-05,5.877633695914859e-06,9.77493494930886e-06,-2.228150810177563e-07],[2.158938986564346e-06,4.358545424225955e-07,-1.1127932605196655e-05,2.1165067464622144e-05,-0.00019765778791783523,-9.822416015523464e-06,-0.00014378741803339158,-8.364119347493495e-05,-0.00023431567138942457,0.0005897200323822816,-0.0001716914283717046,0.000584884211735826,-0.0014749934618669023,-0.00011649038694639562,4.830486162191708e-05,0.00029634043005553174,-0.0003598118248516957,1.6810051443334544e-05,-2.1876025311938088e-06,-5.7766033982195295e-06,1.8918077928052765e-06],[6.05160775853339e-07,-7.413047881882059e-06,-1.4892020835908136e-06,-2.855675933277282e-07,-1.4865504182579717e-06,-2.403202052778136e-05,-2.738708294082448e-06,5.004579298713849e-06,-4.2013711659949035e-05,2.749273144007117e-05,-2.7047150500078807e-06,-4.725857161765646e-05,-3.022802151235964e-05,-5.999604154043673e-05,-6.338367990345046e-05,-4.5950547569670886e-05,4.089636768218925e-06,-3.285650080094961e-06,1.0955929921238791e-07,6.056762478113355e-06,6.183343522790086e-07],[-2.5190253050092366e-06,-8.250568529841581e-06,-4.083220015908131e-08,-1.2026683055828117e-05,2.6906528875475884e-06,-9.157774216540537e-06,1.1813917860279872e-05,-9.140748384567539e-06,1.1080734091334746e-06,-1.0296884524800061e-05,3.83577279166865e-06,3.5075240216170966e-06,1.8662756299964682e-06,-1.1711035915494282e-06,1.2244712260746151e-05,9.317417667387527e-06,5.315060153763754e-06,-4.591971706511147e-06,-3.6124214626055537e-06,-5.919188416276752e-06,7.174840494847363e-07]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.16766420080174677,0.01738011575346427,0.002035627074513973,0.004243055438523939,0.0006430643542284569,0.00036984826491384313,-3.4815163196871637e-05,-2.4272289690222566e-05,-2.3180989694419166e-05,-7.658362769289873e-06],[3.3748594951975876e-06,-1.1737958986198138e-05,-4.852515605257765e-06,-0.000142807989838177,-0.0002653571003141928,-0.0012422471805741094,-0.0016707239365444096,-0.003230479942344714,0.0021168112151577247,0.003169683917982765,0.12879949447233502,0.06756014279211385,-0.0008317498312997917,0.0008393607703547002,-0.0006726826738022764,-0.00015741894514907464,-8.88801160530548e-05,3.1056363883061556e-05,-1.701000076773158e-05,-4.4631597115827375e-06,1.3040154338567468e-05],[-6.906747375349831e-06,-1.655772534666211e-05,-4.9615484275040044e-05,-7.837913962559208e-05,-0.0004206678189517691,-0.0006103189595816283,-0.001548493339164341,-0.0021921732317129318,-0.00183895410328013,5.897954533885023e-05,0.0008400348140475324,-0.004650317759347642,-0.0006878660645366602,0.0062238056090109335,0.0013091658541500022,0.0007667105730841566,6.165032959127741e-05,0.00013721120160144,-3.097351909964746e-05,1.449936508368064e-05,-1.8066247245230836e-05],[-6.365158110485604e-08,-1.5135489154389211e-06,-1.5564358986047044e-05,-1.3699517826339824e-05,-4.793698556244852e-05,-0.000170152938016874,-0.0008495771367964367,-0.0006294029774730072,-0.00011260459215391089,-0.00020801223801564182,0.0012365898908266002,-0.003076636719277066,0.0017502531130537996,0.0010809167779330334,-0.0002872635737072979,-0.0004262948608803251,0.0002666274780646447,-9.029089077611555e-05,2.4795941178728556e-05,-2.0241386464181383e-06,1.5032637342529202e-05],[3.721871526966894e-06,4.7412609358100646e-07,-2.9682734167357122e-06,-9.908015216248643e-06,-0.00010456003117933097,-0.0002023234431284703,-8.00692388923953e-05,0.00018795269609464923,0.00043954347899539416,0.0003108922387559006,0.00033955873478889835,0.0013387339666060523,-0.0010846031934603052,-0.0009772527236590423,-7.164260117099474e-05,0.0003274824336218771,0.00036277023084834185,1.4037844860861094e-05,-1.862784682530849e-05,1.382102050950293e-05,-6.992269150098087e-06],[1.1164618278133235e-06,-5.645292946008184e-07,-1.4113777326107279e-05,-9.898508092339892e-06,-3.588872567359325e-05,-2.0024005414704712e-05,6.557524975082788e-06,-3.8888259654068264e-05,1.740456729998692e-05,3.240340546697822e-06,-8.486582725316096e-05,2.310228175117566e-05,-1.1862144525736402e-06,-3.0165793972665714e-05,-2.0078644871451906e-05,3.3428443556887216e-05,-1.596142590105723e-05,-2.683569476979691e-05,-1.4718900960750792e-05,1.8454487619314327e-06,-3.7040259429053515e-06],[-1.5791265950902823e-07,4.627478773520263e-06,-7.798229135459254e-06,7.063633798879827e-06,-7.679137257208677e-06,4.485661254488616e-06,4.352795660789905e-06,-1.0199930371821822e-05,1.4122178241159779e-05,-3.2204977423470815e-06,5.852516203772319e-06,9.495318552806386e-06,-8.551238693389083e-06,1.4639929183457316e-05,-4.389718196794993e-06,-1.530222996883023e-05,1.9035775633598114e-06,-2.7996982283466783e-06,1.8614563831923545e-05,-8.911349654882937e-06,-2.8149531655649633e-06]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
