# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-d3c4e9b49518 on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-d3c4e9b49518")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-d3c4e9b49518","handle":"hf:abraxas","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.977040498649478,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0000068124569295,0.328205001320107,-0.011926779755235685,0.0022839399367928686,0.00027897152020676605,-0.00016643239247758816,-5.972063441127959e-05,0.000310600924340319,-9.240411814811345e-05],[-0.0001380466820633037,-0.0001922778216145848,-0.0001243910920455494,1.4180778910189216e-05,0.0002259956534822783,-0.002329495155682552,0.0007509920645266335,-0.07652845827369752,0.24094811142360495,0.09766806684515476,-0.03845695225761371,-0.0012806836791027889,0.005183515693431315,0.001104739025253072,-0.0009091923742137715,-0.0004602325524411509,0.0008378830120034685],[8.221205266713552e-05,0.0003045823285325579,-0.00043570970521151185,-0.0009114786262894221,0.00043112074028238385,-0.00018828498030841316,0.011935575690007548,-0.01393608045457981,0.015137594715651488,0.03133190796831813,0.004928151474255399,0.00762066869718597,-0.00020647837434792973,-0.00032678414622150224,9.609487570002999e-05,0.0005766594384068181,-0.00015705021345676826],[-0.0007247873382845232,0.0004305143167853579,-0.0004916365236568345,0.00035736198247117066,-0.00021027567448045616,0.001447325366872774,-0.0025863097090366442,0.0030696988409836855,-0.002716244202030761,0.002842776791969131,-0.004474132944132168,0.0008432108596301619,-0.0006382232729010199,0.0006279073782401018,-0.0005244573979371729,0.00023220869928381057,-0.00013202765369941806],[-0.0007175577793445418,-0.00014599059670639946,0.00045021655328347283,-0.0003802290388495143,-8.874494243233637e-06,-0.00022133522841957803,-0.00039812892811509284,0.0002570240913422641,-0.00044043564217234,0.0003277274980238233,-0.0006198054821026336,0.0003905048043505804,-0.0009321198096870474,-0.0004492280271997129,-0.0005980083203379502,-0.0006054371385732568,0.00038981115361024215],[0.0003671455860525068,-0.000566419851588912,0.0004505844800424668,2.1710816579896377e-05,0.00022567789156889686,-0.00045566973815012074,0.0006763214020926727,-0.0004599265695804032,0.00025780449058754356,0.00020265935262929677,-0.00015269063275526542,0.000628910849329488,0.00017610208350349663,-0.00046645326473407817,-0.0003906595974638574,0.00015170831629213733,0.0002820010789274496],[7.406840617597291e-05,5.123803411616132e-05,0.0004997838619988494,0.0001276515146855497,-0.0005197395103832288,-0.0006855747153110372,0.001104949002423939,9.275202089727466e-05,-0.0004785233636938805,-0.00011230519083385561,-0.00015707538718372698,0.00039685901671833256,0.000480843112480226,-9.771086530286195e-05,-0.00013107244396155858,0.0001671649120832226,-5.9469038886863265e-06],[-0.00014398264446440948,0.0004902096561473911,-0.0003264592139113717,-0.001087249492670817,0.00046290606435217194,0.0003859587702374996,-0.0005438699355121945,-0.000277489982119393,3.9130589796515385e-05,-0.0002076577150429075,-0.0003742983604006398,0.0002595029175217574,0.00010235083361978677,6.21472297660333e-05,-0.00027991422590237973,-0.00021668641794067654,-0.0005899252741339115],[-0.00028987323719710073,-0.00025018334368563915,-0.00015803955001488334,-8.433844794327554e-05,-0.0006332511507749993,0.0005830085475354599,-0.00024030388765375332,4.3166760490117867e-05,0.00017401952048375183,-0.0005029414821798045,-0.000396427928404434,-0.00015528344614622002,5.402013618296309e-05,-0.00012755905629712133,0.0002544077772192576,-6.8411499701406e-05,-4.2073457543972025e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.3503017082204393,-0.009530302728643877,-0.0001293830574290513,0.00046281808687336553,0.0011769563949844037,0.00019206638995827367,-0.00035586599047058643,9.518028461164304e-06],[-8.763765276740143e-05,-4.18209214614832e-06,4.490716560132416e-05,6.752234468546316e-05,-0.00028771593284906304,0.003405501427841789,-0.014666359009601808,-0.07094765313307298,0.24512693874131583,0.03522338592201375,0.03856866796455867,0.002318908718812056,-0.0005747723189269595,0.0013593517201481407,0.00038194062665991373,-0.000247257541383485,-0.00035881239711053713],[4.46511125095014e-05,-0.0008317752391040343,6.331273880603789e-05,-0.00044607200693962487,0.00044863706796911124,-5.15729104273795e-05,0.019938603511244848,-0.015342737674344341,0.0246370644743582,0.02056020484925561,0.02767271424286416,-0.0035105968870840897,-0.00011589751395865495,0.0010433513561206248,0.0007953579126987772,-0.00045877203298769594,0.00030858281443287477],[-0.00040711356781487066,6.286577301647791e-06,-0.0006672140435705433,0.0008770299195361185,0.0004389661599830026,-0.0008668328734676023,0.002391914697059696,0.0022070679496465663,0.002672863648557717,-0.001601388463631882,0.00385516577918332,-0.0033965987366197875,0.0004128137678983613,-8.36474521488531e-05,-0.00017912828034924853,-0.00039194835985759314,-1.1058381843153007e-05],[3.6555887704452086e-05,6.205747903803033e-05,3.374249565184199e-05,-7.19849921542971e-05,0.0005097150622549586,0.0005916607151826159,0.00019849828610187225,7.693387730271709e-05,0.0005209044069834878,-9.422727876567289e-05,0.0002538419573469997,0.00021837662829239242,0.00014858751370467785,-0.00013835318708576539,-0.00019396064004533755,-0.0008657879971064849,0.00023729159761895884],[-0.0004528862051634475,-0.00011980619456301439,-0.00031554731170081604,-6.625464279050929e-05,0.0005183495614700327,-0.0005412587257358821,0.0008297726680906261,-0.00022748402207157812,-6.514270510310253e-05,0.00027906129067581495,-4.1597398387768834e-05,0.0006599720506537338,-0.0001935990976600354,-0.00012672562661936184,0.00019703111178733787,-0.00013792309453846554,0.0003559406143152983],[0.00012885335951504285,-0.00031986070894465205,-8.223538031493872e-05,0.00014651554076494625,0.0001876865418620048,-0.00023169320604918755,0.0003435046816974049,-0.0003828178726670651,-0.0002081397642340773,0.0003417382095159384,-0.0008074510651223972,0.0005948301359537658,-1.1957244994582348e-05,0.0003720291045754831,-0.00012718936725618723,-2.772568154572784e-05,9.690040865326765e-05],[-0.0004965562073792545,0.0012547176792522925,-0.00017644883236652965,-0.00040793488725101044,0.00011094079643962808,-0.00025477373556088333,-0.0007386930456876171,0.0005258951841588484,0.0001576214321078089,-0.00036859073219490856,-3.6350877004284464e-05,0.0005667428260944622,-0.000327454788140442,0.00030271927300410724,-4.496890161973714e-05,-3.408962813469801e-05,-0.000471597644638987],[3.979172636518386e-05,-0.0005313460781480329,0.0003630780597798958,-0.00016892799412362422,0.00027437675797383057,6.959428876849777e-05,0.00018539885086536452,-0.0003185197090572719,6.744872132355368e-05,0.00034675628111589975,-2.6887496786859437e-05,-0.00017590964948693326,6.44975313120565e-05,-0.00013565389352074745,3.258362538378109e-05,-2.321054187488687e-05,-0.00010073723515011892]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
