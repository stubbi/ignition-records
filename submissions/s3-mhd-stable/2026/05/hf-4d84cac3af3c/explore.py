# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-4d84cac3af3c on S3 MHD-stable QI (multi-objective) - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-4d84cac3af3c")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-4d84cac3af3c","handle":"hf:phanerozoic","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":148.96727227492013,"receipt":null,"source":"hf"},"board":{"id":"s3-mhd-stable","title":"S3 MHD-stable QI (multi-objective)","score":"HF score = hypervolume of feasible set, ref point (1, 20). Arena credit = MARGINAL hypervolume added to the community front.","tolerance":0.01,"constraints":[{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-3.5},{"name":"edge mirror ratio","sense":"<=","target":0.25},{"name":"flux compression in bad curvature","sense":"<=","target":0.9},{"name":"vacuum well","sense":">=","target":0.0}]},"boundaries":null,"results":[],"front":[[-12.541780198910486,12.892922713614508],[-12.455454565815002,12.769725813010698],[-12.339380893225332,12.720786598206402],[-12.321462289776242,12.648606584092908],[-12.210110511446189,12.633750581048908],[-12.197083722807655,12.581579156193706],[-12.175479901316123,12.57508628295231],[-12.160513566315286,12.533758946090197],[-12.097428437145112,12.510815888250603],[-12.08159763733175,12.499719654283453],[-12.031863743810543,12.46945977254921],[-12.013982477964603,12.410774817217133],[-11.964464135979364,12.357723893311048],[-11.960417990011411,12.321057053691828],[-11.934848246348269,12.319850054736577],[-11.928112771407958,12.31890357221669],[-11.919656909542692,12.310090495421287],[-11.899927245208517,12.303187128481435],[-11.879135376755528,12.245021971182908],[-11.871733062028104,12.23993911152161],[-11.869374602379741,12.239118527731904],[-11.838080175976568,12.219537519787588],[-11.814448396811763,12.217483735187276],[-11.78864681707816,12.214945762444376],[-11.78829473387737,12.20057259081323],[-11.772439358823954,12.184233061462358],[-11.76361528094247,12.108128503894047],[-11.707610774552169,12.090413503226406],[-11.644631841134549,11.971214026025157],[-11.61825028743687,11.87500556120983],[-11.617770527993164,11.831795240572879],[-11.57556277615127,11.82237908032035],[-11.559774142580917,11.8203409539132],[-11.539669653537672,11.629417308467817],[-11.419391423539405,11.52713202651542],[-11.40572568526273,11.43047650124416],[-11.332014991959815,11.423603508226531],[-11.290477704827332,11.403650496940012],[-11.28634102080852,11.36268936781841],[-11.280390001988636,11.359536879391356],[-11.24495403494663,11.356408401615486],[-11.213526731276941,11.285371308484871],[-11.089551367439164,11.25123086149385],[-11.062973921324927,11.119376296580747],[-10.86538823002926,11.11326094247429],[-10.800224872231441,11.035926228399584],[-10.52575803407956,11.027385708353519],[-10.518378711146013,11.023187678622762],[-10.514865980406183,10.986164609057305],[-10.502987501659419,10.9795812956178],[-10.47037602273598,10.946836097858677],[-10.3738680137751,10.925958745434519],[-10.24685964191221,10.919952854199261],[-10.235054650503772,10.86338606955023],[-10.156608855240929,10.862036896267867],[-10.07105952223424,10.815766428697856],[-9.961221704034138,10.814418277491916],[-9.812468375832736,10.801063345451487],[-9.792546155247303,10.79938878401354],[-9.78882615441725,10.79264312194989],[-9.779476426267665,10.674586943232418],[-9.751496087557122,10.567687693782648],[-9.743425260079869,10.539000750521897],[-9.646264645971328,10.533693340244081],[-9.614000762329715,10.505962844694833],[-9.565153486729564,10.50526197147502],[-9.544590564779373,10.447756594366314],[-9.488473018875453,10.380399918223214],[-9.419487202685676,10.365714671489048],[-9.394919331057698,10.35535647847535],[-9.319826007209542,10.334681900038074],[-9.301972911475694,10.321209946009795],[-9.243876606714673,10.320488148161479],[-9.237050437110252,10.307317972829345],[-9.208692600533608,10.222597658696584],[-9.204831061908676,10.168653301975093],[-9.11662687737833,10.091961814034347],[-8.96532475558848,10.051786240475925],[-8.888274953030695,10.031682262117137],[-8.84692500433777,10.02564843048318],[-8.804372211497443,9.9652824219786],[-8.736646535861412,9.959181333323166],[-8.690249880116854,9.933676629219804],[-8.524593133010018,9.896696572982242],[-8.486628890066612,9.854714807116649],[-8.417398432711975,9.852470649133465],[-8.401420369501809,9.815733619504392],[-8.338376069176766,9.787856090604256],[-8.234669926787168,9.77779004423917],[-6.009315854024065,8.223806514655163],[-5.96175483847192,8.169133857046186],[-5.928027063418275,8.127059195631487],[-5.896154103763486,8.112494132408122],[-5.868283617277536,8.084867742626448],[-5.855953258414983,8.08231412785271],[-5.837387734944289,8.057140556352051],[-5.816228689248127,8.047491513064417],[-5.804268131493567,8.006439806544794],[-5.787838434620334,7.980470622490049],[-5.76208636340534,7.973392473976009],[-5.751966183382472,7.961021772633135],[-5.699629147911956,7.937013933951895],[-5.699148702616081,7.930193585791856],[-5.680750973490138,7.925698638250386],[-5.666364312535243,7.91138175346864],[-5.639367832435729,7.875924161041118],[-5.243045488262181,7.561635821979782],[-5.182559818953157,7.548927459255129],[-5.181499023834763,7.527844291824466],[-5.171719099295762,7.50424522832228],[-5.1309151907848225,7.497531601397677],[-5.125929021997477,7.468597922658724],[-5.085947290963406,7.414093727975241]]}')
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
