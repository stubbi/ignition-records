# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-306ce78ec45a on S3 MHD-stable QI (multi-objective) - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-306ce78ec45a")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-306ce78ec45a","handle":"hf:scadena-pf","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":129.796069251409,"receipt":null,"source":"hf"},"board":{"id":"s3-mhd-stable","title":"S3 MHD-stable QI (multi-objective)","score":"HF score = hypervolume of feasible set, ref point (1, 20). Arena credit = MARGINAL hypervolume added to the community front.","tolerance":0.01,"constraints":[{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-3.5},{"name":"edge mirror ratio","sense":"<=","target":0.25},{"name":"flux compression in bad curvature","sense":"<=","target":0.9},{"name":"vacuum well","sense":">=","target":0.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.9996110108014289,0.022005914969863788,-0.021965025615036327,-0.0021853147554408286,-0.0006680335210482003],[0.0012811936149116781,0.0013013120459440587,-0.005110185695351067,-0.04495180375170096,0.11276823952328242,-0.019899593658390165,-0.004676985490319721,-0.0015748780901736143,0.00015131543581392565],[-0.0006567727295024764,0.0024989637723126477,0.003666166637498808,0.0068668157557083545,-0.0011542050577026362,-0.005989118605029144,0.0027286766124843096,-0.0004471179098308057,0.00012705892113799784],[0.00035348531565650485,-0.0008384950357385711,0.0014341887072372292,-0.0012841907082948893,0.002136370240350154,0.0012265750223099628,-0.0008463260372895103,0.0006064429172585712,-0.0001893616452492338],[-0.00013534342253098783,-0.00013191537059706164,0.0005051410995182739,0.0002926516441702224,0.00020774010691250095,-0.0003784159575888594,0.00045894538528465167,-0.00020861317053146857,1.9995507365539807e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,-0.2110388490219284,0.009870742960666987,0.0024086563793304207,-6.602495228184765e-05],[-0.0006945105745565765,-0.0018435989990892416,-0.015511870522495185,-0.08026744033315604,-0.11410403800456524,0.027423448300012667,-0.0031884634782702904,0.0003117363870343521,1.0458552826995025e-05],[0.00020419855318747876,0.0010453083903635173,0.003127042568266631,-0.01574668325966946,-0.002697671036275134,-0.002466852986097279,0.000315654941100668,0.00025972982546444874,-0.00030323249786066227],[-2.7284302173653075e-05,0.00017224815056030647,0.0027111314567235044,0.0004183263900368198,-7.461398364091389e-05,-0.0004575814611092571,-0.0004950745420664497,-0.0008264015859703429,0.00044076290401166135],[9.26515664862218e-05,0.0008288803724282358,1.8629714805319377e-05,-9.695528635523212e-06,-0.0003414670707888683,0.00012350432827229745,-0.00032092523349573605,0.00032147831904219185,0.00010415865589869233]],"n_field_periods":3,"is_stellarator_symmetric":true},{"r_cos":[[0.0,0.0,0.0,0.0,0.9996110108014289,0.01972509747193479,-0.023389066824125043,-0.0022381401742799334,-0.00023904167855430005],[0.0012053421209888317,0.002519059069588818,0.005721840487743953,-0.08031907198121704,0.1282043244723084,0.0007279681635356371,-0.006380103061395043,-0.0031647257913077426,-0.00023625662774487727],[0.00012784111505789912,-0.0009787604903216092,0.002157745848724047,0.017326493268977543,0.0050666255588513774,-0.012809043147204316,0.0018450989620048435,0.0001673130084302799,0.0001244724224429922],[0.0006999114698930578,-0.0023145184957052605,0.00023627210412432845,-0.0032431778631379824,-0.00013691621155842773,0.0033953176666265362,-0.0005607672370353657,0.00016205306867761205,7.25728361690461e-05],[0.0004649457602515956,5.660067441278792e-05,0.0007673471687492638,3.1092410394102375e-05,0.0002885397917266325,-0.0004352728751778614,-8.551968065363394e-05,0.0006159417427238303,-0.0004195477418606106]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,-0.1891452759074933,0.013070488698519062,0.0016030269989183615,0.0004010401969288764],[0.0002796095050242776,0.0021049312246916624,-0.0015000633425582821,-0.08327036767419518,-0.17328593638086598,0.007169186378969485,-3.5620870860964926e-05,0.0013759519221040594,-0.00016727749923174087],[-5.719783831726049e-05,-0.0001585352019595434,0.014706698913269315,-0.007971577389874075,-0.006869116399585319,-0.0063665322823160415,0.000525693186906029,4.359603883014633e-05,0.0004508149522158064],[-0.0006418545134035972,-0.004569010221468177,-6.029370343221741e-05,0.002290351130205448,9.455869833926148e-05,0.00014282494320343216,-0.0010830777360082678,-0.0011152860508108567,-0.0001625244552655988],[0.00037025928487462146,0.0004196291670234255,0.00041384439201349547,-0.0003598467293377737,0.000242721874767323,0.00033620440610069257,0.0003652772864070115,-0.00013154659081149705,0.000650073972298454]],"n_field_periods":3,"is_stellarator_symmetric":true},{"r_cos":[[0.0,0.0,0.0,0.0,0.9996110108014289,0.016848089951940086,-0.02228447103466099,-0.0031392882256276707,-0.0003304910748085385],[0.00020284983166181448,0.0019140059832413489,-0.0014929402613197108,-0.033385080644496155,0.09164311502611518,-0.019603094302641694,-0.0015627713043373035,-0.0003129023952776277,-0.00023520652421165297],[-6.572611457688361e-06,-0.00026225729282237193,0.005489993331968919,0.010125379032085654,-0.009290130306679283,0.0005550735962567839,-0.0014139169949432362,0.001130524606845493,-0.00014333345610041527],[-0.00042845167496973044,-0.0013649290183295054,0.000847071455779589,-0.0016313944198430123,0.0014866701929391016,0.0009233369097774043,-0.0009445222333237939,0.000264737758822898,-0.00012752844424005874],[8.44397229829148e-05,0.00013427746460631428,0.0006344053057140883,3.364467177257995e-05,0.00027903490962640713,-0.0005368598982449427,0.00011406463147155195,0.00012872589813478274,-0.00011381095642427106]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,-0.1768955031486565,0.009439126566497931,0.0013637640811847154,0.00026203969683561627],[0.0004030241780218041,0.00034422541681875863,-0.006489098347866326,-0.07170864069760786,-0.09354487311123359,0.028651335343458487,-0.0012332189884131028,0.0012805770505309047,-0.0004497200148864069],[-0.00012125957501413415,-0.00026055199445722824,0.0010253647456473379,-0.005639862629770677,-0.0010931645308070493,-0.004864749384016203,0.0004805260663405057,-0.0010673318579975388,0.0001197599755874649],[-0.0002262921885955234,-0.0006871575291261929,0.0010631945114736444,0.002953552199441421,-0.0022043263449757016,-0.001010536960542296,0.0006472098373962037,-0.0005832867757867397,0.00033052623711220366],[-0.00014556680291025615,0.00029294967654339897,-0.0003734658247945093,-0.000154372652946607,0.00046577416803182523,0.000505913859588021,-0.00015729522995768417,2.224723529608808e-05,0.0001088044076202154]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":[[-11.131091191568611,11.95183306114229],[-8.459092136241324,9.97796869711918],[-5.601926188693859,7.934314023953283]]}')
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
