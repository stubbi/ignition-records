# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-fd8fda240377 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-fd8fda240377")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-fd8fda240377","handle":"hf:nailongno1","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.373201250926151,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.5999999999999992,-0.062321448521941866,-0.04781136557586419,0.007720099814101252,-2.3028084891757117e-05,0.00036479148146669735,-4.836731003692421e-05,-2.6713902858546242e-06,0.0,0.0],[0.0,0.0,-8.722272164765008e-05,-1.284496769742824e-07,0.00020381941578026584,0.002097032945288353,0.0011892773425524208,-0.013952222006165197,-0.01398162770276512,0.16710687927169826,-0.1127706064664363,0.024746450242139683,0.0062060878628513085,-0.003729206902687917,-0.000746380268501214,-7.404046072139282e-05,0.00019665110017426434,0.0,0.0],[0.0,0.0,5.691445634276306e-05,-9.39537583514009e-05,-2.4339349333482184e-05,0.00015246818987920535,0.0013396153373901327,8.488553259067971e-06,-0.002997864653746206,-0.005523521402910273,0.030289078104287957,-0.011105652594678425,0.002834035602965802,0.0005952711017318013,-0.00021166597295828549,0.00011440778246263229,-7.277826991604434e-05,0.0,0.0],[0.0,0.0,1.1919611273119015e-05,-2.8798467591535737e-05,1.950347147097042e-05,5.751393936846358e-05,0.0004839374574180451,0.00015672392451058668,-0.0022967568479909384,0.007827321779916956,-0.0006083852729853254,-0.0016672868872925884,-0.002268451513573553,0.0022045679697722774,-7.002147187870969e-05,-8.816112133939971e-05,-0.00015498494991982552,0.0,0.0],[0.0,0.0,-2.785279955046199e-05,-0.0001294304803251962,0.00022637564682365712,-0.000245068397201284,0.00015894536670713863,9.585991571540227e-05,0.00036406878115250406,-0.0017860815552940385,-0.00010996479861022354,-0.001204055154025465,6.824502452428281e-05,-0.0011556833467121213,0.0007071956108288885,-6.147238467761669e-05,2.30737421602031e-05,0.0,0.0],[0.0,0.0,1.108698659385942e-05,-0.0001311076679302248,7.770094566347894e-05,0.00017831111411533804,0.0001769153036050064,7.4666258823296e-05,-0.0003410204609958892,0.00042416862174031087,-0.0013614751150976176,0.0005501452288984325,-0.0003951028472060781,0.00017711674484443854,-0.0004710025361364745,9.754554855297601e-05,-5.2882545168037964e-05,0.0,0.0],[0.0,0.0,3.669608302332585e-05,-0.00014541212150212245,0.00014814712607082712,-0.0001443179935200907,6.613846082368101e-05,0.00019002764882813207,-0.0008650990515194964,0.0005270883370886379,8.890459421384946e-06,-0.0004760550338291664,-7.364213678398527e-05,0.00010832745928695406,-0.00026579847326899835,1.642947775011615e-05,5.192982026709345e-05,0.0,0.0],[0.0,0.0,1.4045864567483183e-05,8.26192404255525e-06,5.734871327015478e-05,-0.000125034109688702,0.0002087909225069096,4.948318996716013e-06,-0.00012711660434661418,0.000285905096609582,2.0696023235229766e-05,0.0004270742814338317,5.019331989120009e-05,-9.67595508324823e-05,0.00022256524514777337,1.9146091941649253e-06,7.910441671933694e-05,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.3148324887342109,-0.046565913105448296,0.003127595649251543,-0.0022869968272488943,-1.0603240137965785e-05,0.0002975802720563611,9.379876834374987e-05,0.0,0.0],[0.0,0.0,4.741655249019026e-05,9.025703610928353e-05,0.00018958124637019627,-0.0019379891926479182,0.0026886704382740956,-0.0018992656214354793,0.02442379013667699,-0.233033257175859,-0.13418263392616325,0.008326395011708686,-4.563902036187678e-06,0.000505074778817477,-9.0005888571302e-05,-0.00014692960795138706,-0.00011326189996399409,0.0,0.0],[0.0,0.0,4.011323312126986e-05,2.903518637410313e-05,3.0386290782123183e-05,0.0002637466534813023,0.001204720142489629,-0.001023204654990567,-0.0017278511564579099,-0.020130767808522538,-0.026076460087460666,0.0006084554042243872,0.004663006899191874,0.0001687130871297993,-0.0005740526781944524,-8.01066355992356e-05,9.294032187939278e-05,0.0,0.0],[0.0,0.0,4.243682133557331e-05,5.2631121356311744e-05,-4.624157458170735e-05,-0.00023633951156813455,0.00017741585319432204,-0.002530305653977138,0.00025266921094352704,-0.014762403061354132,-0.021943567352347523,-0.013591072705320688,-0.0012156408253930142,-0.000981449129359641,-0.00018093527621943097,9.810481174422409e-05,0.00021115533494344812,0.0,0.0],[0.0,0.0,-1.851649088462567e-05,9.64465644085839e-05,4.2954988296790524e-05,0.00018844050315279808,0.0009200434578863068,-0.00042687054328688454,0.0003983492474165704,-0.003802104901203492,-0.007085097785520404,-0.0016509196683823046,-0.0006679315013610321,0.0005628332033962709,-0.0001463819881952451,-8.767201393317317e-05,-0.0001654176133118403,0.0,0.0],[0.0,0.0,-1.0781650620105921e-05,0.0002069108997446802,5.31556997797274e-05,-9.611237776991624e-05,-5.4176469531041154e-05,-0.0015616332778744173,-0.0006782276994548009,-0.002385786214378118,-0.001243358581446091,-0.0026875473311755347,-0.0005246700207667067,-0.0009825661977493278,2.8679842684331943e-05,-9.752019062507492e-05,2.7764798383851005e-05,0.0,0.0],[0.0,0.0,-7.871165823532037e-05,0.00014144036307453254,-3.618213426363329e-05,-0.0002463380679747876,0.0003025905442198973,-0.000621204435214572,0.0009260256070321802,0.00011854423714347393,-3.432116844180957e-05,-0.00031447855599125,-0.00018388867024673897,-0.00029297950039981985,-0.0001448439991734533,-2.1332607930860456e-05,5.989395217243937e-05,0.0,0.0],[0.0,0.0,-4.6395655782094994e-05,0.00010174623718058908,-1.4115815611083745e-05,0.00010541730525144975,-6.549284526280376e-05,-1.1140658718098353e-05,0.00025361305656224564,0.00028230732602507974,1.6650571099834956e-06,-1.240228278126219e-05,0.00023346920058446048,0.0001787294752332906,-1.0986943017799067e-05,-7.546877914944031e-05,-7.688325983993752e-05,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
