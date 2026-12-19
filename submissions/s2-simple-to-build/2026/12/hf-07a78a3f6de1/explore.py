# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-07a78a3f6de1 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-07a78a3f6de1")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-07a78a3f6de1","handle":"hf:student_qis3_2026","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.0,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.9999982868893567,-0.060466749075472226,-0.000771552396046029,0.00218852470000581,-7.168449674605104e-05,0.0006261279057036449,0.00031453935145862123,0.00016362960367677097,-5.855190488043769e-06,-7.202998382555918e-07,0.0],[0.0,-6.575400096443756e-08,-1.4894405505616362e-06,-1.6605916968418105e-05,-0.0011101515351381972,0.00012133998336088492,-0.0030295827265786955,0.0016782472812396927,0.002922822287304914,0.011351979142751467,0.13351108664597539,0.06721929563807907,-0.014171770825504734,7.517799251965364e-05,0.0025930885956566094,0.00023441607188029969,-0.00014062487601056669,-7.532058438952062e-05,-2.8806975189759913e-07,2.439840614019166e-07,0.0],[0.0,-1.8152290681649138e-07,1.8274151117677847e-06,-5.437158854653177e-05,-0.0005247170464384128,0.000989791774505336,0.0001260465227392556,3.102035870277347e-05,-0.0040295521269980384,-0.011005634741367414,-0.00856993767663523,-0.007018916059607333,0.010929835373556993,-0.0034611815165536772,-0.0008079101960511335,-0.0016198848243395103,-7.654935919006448e-05,-0.00012558620511032197,1.3947217397473572e-06,-1.4321663448399449e-06,0.0],[0.0,-3.2504397916926914e-07,-6.073090953063739e-07,-2.2407993062353755e-05,-0.00011727994395399791,0.0010038593617774576,-1.8737018299751093e-06,0.0025726909905679544,0.0008459716875110497,-0.001710052142366695,0.0028000205876884325,0.0010861147674054556,-0.0016826420393116005,0.0016197678039411424,0.0011778357347412079,0.0006157354100101215,0.00042779875753991156,0.00015147107638675253,6.43947833124822e-07,6.935341297282579e-07,0.0],[0.0,1.4203874864382593e-08,1.4336779024687257e-07,0.00010057232969763176,0.00014576795418023956,7.109539518271286e-06,-0.0009951201749080131,-0.0004603768506529675,-0.0007973324161484105,-0.0011356915545583826,-0.000966346190334105,0.0018907820339785718,0.0015061743279104792,0.001274813274368787,-0.00027172618103648097,9.912523848764654e-05,-0.0003331226908504559,-5.8988068428066e-05,-4.315069047451637e-07,9.046948445750308e-07,0.0],[0.0,-5.683435243032154e-08,-1.9360413884753449e-07,2.7790026004881584e-05,1.5579689612101443e-05,0.00019632753528639588,8.208894197350047e-05,5.8685255855177815e-05,2.672883466521789e-05,0.0002678206582335516,-0.0002431064504005946,-0.00019885411378392067,-3.503198647644991e-05,-5.721657236872595e-05,-0.0002711567881523217,0.00017623432574014993,-2.248448142570577e-05,8.765986003959478e-05,4.271430567650508e-07,-9.368825752290139e-07,0.0],[0.0,3.518893038898521e-08,1.0830124550325616e-08,-5.14047437337143e-05,-1.2761153551496573e-05,0.0001132277352568869,6.894912251971487e-05,0.00011541343813888706,-7.946627846046771e-05,-7.871230114569072e-05,-0.00015455720821157354,-0.00039205513937028613,-0.00019862511771251323,-0.00014576234800484406,0.0003657996989637777,2.5366222283099583e-06,-1.2573651869791944e-06,2.849145725047232e-05,7.108758248970352e-08,6.205848691041561e-07,0.0],[0.0,3.3414167650087855e-08,9.898517052516508e-08,2.3951777803760867e-05,2.58715786071897e-05,2.0687433764014162e-05,-5.0722571507595656e-05,-4.263558618796767e-05,2.6630421759138943e-06,4.5177558251148594e-05,-4.062912021206499e-05,-9.964287005804683e-05,-4.344115006474832e-05,-6.167484114309149e-05,6.617411488923537e-05,-9.874795185347569e-05,4.269747370464373e-05,-1.1359497330138261e-05,1.438672303409759e-07,1.2989393965535228e-08,0.0],[0.0,-2.4288279168946123e-08,6.801449881819094e-08,1.2704411213674997e-07,3.923888170760021e-07,-1.3254704109414474e-07,6.147780772545604e-07,-1.8492194780186924e-07,-2.7284060629632503e-07,-1.8899574832429685e-07,-3.845124262220662e-06,-4.5987104565596405e-07,-8.551936246283498e-07,9.153213257695283e-07,1.2237871192430938e-07,6.605865986746407e-07,2.2889555202377844e-07,4.2826071146601554e-07,1.2859039385662195e-07,-4.0170862231088024e-08,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.20344595717341474,0.007041748009678123,0.0053035763916523685,0.0017374457096045218,0.00016815172199321278,0.0003590112240489042,7.731262028720404e-05,-6.040540723637875e-07,7.324856301458724e-07,0.0],[0.0,6.067620314256006e-07,6.449856801301804e-07,-5.153771916461389e-06,-0.000615495965269993,0.002385778875776173,-0.0033048309697276384,0.008095668417432719,0.0018849891498274836,0.012821355559999791,0.11166901751627778,-0.0792398637281472,0.009101902151662346,-0.002885518255481251,0.0015870579033952586,-0.0014636107975143828,0.0005529567344370034,-8.683818440516418e-05,-3.0389354733480566e-07,-1.7762568961293078e-06,0.0],[0.0,-4.431847289340823e-07,-2.0764444030899985e-06,-0.00010096459272478495,-0.00021228122895860968,0.000965401029646103,-0.0016651490383304218,-0.0009271195795362363,-0.002353926062437801,-0.008089157685345703,0.01351123931222422,-0.0025717992589518275,-0.0014129762749155892,-0.0011253778435682503,0.001010978612803289,-0.000563497308056869,0.00024454134396203407,1.8199373942521733e-05,1.1905460810891691e-06,2.095262230523802e-06,0.0],[0.0,9.666482109792135e-07,1.856207513952268e-06,4.870362425127594e-05,9.341380066795835e-05,0.0009808286146006195,-0.0005402732521572818,0.001919489363382941,-0.00198016597860133,-0.0010502427618455175,0.00264233089935578,0.00124228792014876,0.00018326801217099945,-2.2857287009776996e-05,-0.00023363288276667107,0.0004262091537252309,-8.071049081063245e-06,1.7531760531302522e-05,-5.932615686253441e-07,-1.8415567605026593e-06,0.0],[0.0,-3.8492575726719756e-07,6.539774452508774e-07,-3.9854111446006525e-05,-5.873696424455305e-05,-4.329315972292014e-05,-0.0007533768160808589,0.0002957803561902187,-0.000772092961579847,-0.0012553439466109753,-0.001048691942787671,0.00025321822645786086,-0.0009585797027076318,0.0009650969517557347,-0.00045566914394565305,-8.30552665741093e-05,-0.00010003345803393311,6.554499607932995e-05,-3.358984853243023e-07,1.2929512394753424e-06,0.0],[0.0,-1.6224660097993485e-08,-1.808911393145114e-07,-1.114006596591958e-05,0.00010720192932225425,0.0001002347449960201,-4.6249766592298e-05,-8.070144690685455e-05,0.00031220608141222596,0.0002609019499514616,-0.001107545942106027,0.0004752416624651871,-0.0002382819473526442,0.00018097651160370096,-0.0002479603620432555,9.297286131410213e-05,6.934525686633659e-05,1.0701913217131508e-05,3.5088814247740987e-07,-7.382516133207098e-07,0.0],[0.0,1.1064717838789337e-07,-1.5261949581099868e-07,-3.5863312411533585e-05,1.5813782382198845e-05,3.403088538709783e-05,2.1749966945111116e-05,-0.00012713227462376716,-0.00021356560249522827,0.00019683377864101954,-0.00034642129006416997,-0.00022224668193610004,0.0002445907147135324,5.326863184315417e-05,-0.00017651657262357276,8.429065336268125e-05,-2.0930474379431747e-05,2.4205803353443453e-05,1.8069184746808503e-07,2.8960250950982955e-07,0.0],[0.0,9.922960391602768e-08,3.8602701181461e-08,1.698034301407394e-05,-2.875486416883831e-05,1.04413513658835e-05,-1.3666268387503249e-05,-4.061941876108789e-05,1.4003653616507133e-07,7.245742122377385e-05,6.630750585916264e-05,-1.71450568564862e-05,1.647903416449436e-05,-8.441043786113322e-05,4.137583428028667e-05,5.9413622590067346e-05,1.9533606134884412e-05,3.1311033061971745e-05,2.412360284810089e-07,1.5991924729150238e-07,0.0],[0.0,-1.725740381743934e-08,3.030614413619014e-08,1.6313076691045923e-07,2.971475991021397e-07,1.1687178928260574e-07,-7.719462725757705e-07,-1.7781122279864102e-07,-1.3447810765020416e-07,1.2204544957426042e-06,1.8550055005093716e-06,4.45870174991484e-07,1.1509762819253696e-06,1.397167664214244e-07,8.367601653975637e-08,5.415308340119261e-07,4.3913601399066204e-07,5.372192761501468e-07,1.5109602052516314e-07,-1.9044885339778225e-07,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
