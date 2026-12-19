# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-8eb278a450e7 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-8eb278a450e7")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-8eb278a450e7","handle":"hf:student_qis3_2026","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.0,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.9999982868893567,-0.060648330904527696,-0.0007738693702083293,0.0021950968462520737,-7.18997655050482e-05,0.000628008169684737,0.00031548391407561406,0.0001641209838679925,-5.872773642662519e-06,0.0,0.0],[0.0,0.0,-1.493913345007767e-06,-1.6655784586941882e-05,-0.0011134853235320057,0.000121704367695302,-0.0030386805726044575,0.001683287062865037,0.002931599531410935,0.011386069170207177,0.13391202084010745,0.06742115538473997,-0.014214328695851595,7.54037522569499e-05,0.002600875648496419,0.0002351200240481084,-0.00014104717293552334,-7.554677233063029e-05,-2.889348262276219e-07,0.0,0.0],[0.0,0.0,1.8329028448361564e-06,-5.453486659021505e-05,-0.0005262927733045942,0.0009927641221765232,0.00012642504082555967,3.111351293311213e-05,-0.00404165288413617,-0.011038684695545694,-0.008595673225213716,-0.00703999388561216,0.010962657702006114,-0.0034715754550418264,-0.0008103363527960318,-0.0016247493433315208,-7.67792371455902e-05,-0.00012596334086140403,1.398910093320172e-06,0.0,0.0],[0.0,0.0,-6.091328463433299e-07,-2.2475284332811274e-05,-0.0001176321359778838,0.001006873954455468,-1.8793285621972568e-06,0.0025804167893384287,0.0008485121430291009,-0.0017151874340855138,0.002808429057921731,0.00108937637331358,-0.0016876950184086324,0.0016246319715205453,0.00118137277898968,0.0006175844652954372,0.0004290834384934849,0.00015192594448401004,6.458816104014731e-07,0.0,0.0],[0.0,0.0,1.4379832415151782e-07,0.00010087434870573276,0.00014620569578438443,7.130889486794623e-06,-0.0009981085237816107,-0.00046175936371799144,-0.0007997268077884959,-0.0011391020397072066,-0.0009692481308456189,0.0018964600581046335,0.0015106973739402404,0.0012786415424599845,-0.00027254217557412807,9.942291187649834e-05,-0.00033412305929144824,-5.9165209774696834e-05,-4.3280272127592996e-07,0.0,0.0],[0.0,0.0,-1.9418553265788743e-07,2.7873479536427774e-05,1.562647546679244e-05,0.00019691710746443312,8.233545531276022e-05,5.8861487854742915e-05,2.680910143598431e-05,0.0002686249244744932,-0.000243836499801197,-0.00019945127328477327,-3.513718763703985e-05,-5.738839390737077e-05,-0.0002719710728014278,0.00017676355794957982,-2.2552002390948127e-05,8.792310286253651e-05,4.284257686472281e-07,0.0,0.0],[0.0,0.0,1.086264744687314e-08,-5.1559112333515244e-05,-1.2799475333933498e-05,0.00011356775848588657,6.9156176941696e-05,0.00011576002504020503,-7.970491593332197e-05,-7.89486744224045e-05,-0.00015502134397196867,-0.00039323248213115784,-0.00019922158953747572,-0.00014620007277362738,0.00036689819655826353,2.544239712479057e-06,-1.2611410584115644e-06,2.8577017182155422e-05,7.130105871339633e-08,0.0,0.0],[0.0,0.0,9.928242328950492e-08,2.4023705064432823e-05,2.594927103543952e-05,2.074955818973192e-05,-5.0874891542153e-05,-4.2763620981324925e-05,2.6710392995652876e-06,4.5313226594245135e-05,-4.075112958207119e-05,-9.994209789605898e-05,-4.357160396884666e-05,-6.186005087625393e-05,6.63728359549688e-05,-9.904449224943206e-05,4.282569434639942e-05,-1.139360993473327e-05,1.4429926406572358e-07,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.2040569059937553,0.007062894400097577,0.005319503047483156,0.001742663264288019,0.00016865668211931854,0.00036008933583283486,7.754479031809654e-05,-6.058680485570722e-07,0.0,0.0],[0.0,0.0,6.469225740645052e-07,-5.169248709003314e-06,-0.0006173443015020351,0.0023929433769046297,-0.003314755387054148,0.008119979734001586,0.0018906497779050437,0.01285985812924904,0.11200435991122155,-0.07947782127688037,0.009129235191156828,-0.002894183475467681,0.001591823843045094,-0.0014680060251345461,0.0005546172651710484,-8.709895973370822e-05,-3.048061405700453e-07,0.0,0.0],[0.0,0.0,-2.0826799718680464e-06,-0.00010126778969993445,-0.00021291871012665354,0.0009683001318372325,-0.0016701494858929757,-0.0009299037224177265,-0.002360994909472149,-0.008113449450166562,0.013551813604453122,-0.002579522379849581,-0.0014172194469123328,-0.0011287573566119988,0.0010140145846135092,-0.000565189492165148,0.0002452757023523104,1.82540267171239e-05,1.1941212945458933e-06,0.0,0.0],[0.0,0.0,1.8617817106908634e-06,4.884988138115965e-05,9.369432259188615e-05,0.0009837740458756964,-0.0005418956943559523,0.0019252535957054123,-0.0019861124229815143,-0.0010533966440132217,0.002650265826981473,0.001246018514503561,0.00018381836656190334,-2.2925927511307858e-05,-0.00023433448301521964,0.00042748906109377514,-8.095286465691063e-06,1.7584408460825953e-05,-5.950431348974923e-07,0.0,0.0],[0.0,0.0,6.55941341482862e-07,-3.9973793462360904e-05,-5.891335152456672e-05,-4.342316921157756e-05,-0.0007556392089219426,0.0002966685854880872,-0.0007744115590620688,-0.0012591137482524497,-0.0010518411678410876,0.0002539786415523289,-0.0009614583204334805,0.0009679951408000462,-0.0004570375197532977,-8.330468178904657e-05,-0.00010033385880880978,6.5741827899388e-05,-3.3690718948443533e-07,0.0,0.0],[0.0,0.0,-1.814343559490895e-07,-1.1173519617468888e-05,0.00010752385703793669,0.0001005357502362484,-4.638865478026286e-05,-8.094379359426253e-05,0.0003131436372122627,0.0002616854392906552,-0.001110871905896135,0.0004766688146047222,-0.0002389975087561056,0.0001815199846115199,-0.0002487049877550971,9.325205909582615e-05,6.95535008809502e-05,1.073405109466043e-05,3.519418606229877e-07,0.0,0.0],[0.0,0.0,-1.5307781261523592e-07,-3.597101004640305e-05,1.5861271218181424e-05,3.4133080238110135e-05,2.18152821611625e-05,-0.00012751405322624092,-0.0002142069406408596,0.00019742487106937096,-0.0003474615942385368,-0.0002229140893893616,0.00024532522136432375,5.342859770454502e-05,-0.00017704665242124115,8.454377844785447e-05,-2.0993328656847458e-05,2.4278493453603943e-05,1.8123446562864984e-07,0.0,0.0],[0.0,0.0,3.8718625209032955e-08,1.7031335035137224e-05,-2.8841215112288277e-05,1.0472706775390659e-05,-1.3707308232510766e-05,-4.0741398997607674e-05,1.4045706630370517e-07,7.26750110772987e-05,6.650662749837935e-05,-1.7196543513712883e-05,1.6528520753576926e-05,-8.466392265951499e-05,4.1500086034882126e-05,5.9592041877124606e-05,1.9592265612766947e-05,3.140506018828397e-05,2.419604609989699e-07,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
