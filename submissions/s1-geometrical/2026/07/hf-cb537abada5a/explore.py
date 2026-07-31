# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-cb537abada5a on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-cb537abada5a")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-cb537abada5a","handle":"hf:DIL","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.9774780693756493,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.3194936953983882,-0.005308637858590589,0.0025661603710744893,0.00017092875022523056,-9.916120897010245e-05,-0.0007300963342840555,-4.2235307960578e-05,-7.09311971836072e-05],[-0.00012247177864827674,-0.00032485360689672087,-0.000299610006227733,-0.0002069400127724865,-0.0005954200510285056,-0.0008417973708650937,0.0005467199099103313,-0.05790870489862469,0.23862357689716068,0.07020396867649574,-0.037018563566211485,-0.0011261724960561134,0.0038342284451338016,0.0011576001445095145,-0.0005567471597195475,-0.0006624945293363012,0.000742571325153713],[7.283399408969134e-05,0.00026724080925807345,-0.0007146151075726348,-0.0009106743027252784,0.0007408191703122255,-0.0013045415494645635,0.012510375488685648,-0.007127107424624115,0.015262107850840815,0.026119266043421328,0.008544937816250592,0.00662389366070002,-0.0011986103544166888,-0.0004974469292211893,0.000424465379257385,0.0005082259701954732,-0.00013907144231833698],[-0.0006424502850547275,0.0003858048216058826,-0.0004264929517230628,0.0004921169659432151,-0.00048117786339133375,0.0008199382315288038,-0.003980746127685548,0.003670349632537835,-0.0008780596358718739,0.001947349221009944,-0.00362864212767251,0.0008801881363750258,-0.0009730310011736992,0.001510496701167911,-0.0004758927051989648,0.00021364960989986686,-0.00011725521537103768],[-0.0006349614750894509,-0.0001278455610930551,0.000412522133453208,-0.00029051363745342165,8.640217846445273e-05,0.0004594471165769152,0.0005683301771215062,0.0016129175019787537,-0.0011796276490986955,-0.001767724756145842,-0.000871952203284482,0.000983683472758429,-0.0009369752690020265,-0.0003144584970177544,-0.0005377167065233067,-0.0005363856584205805,0.00034532880937816415],[0.0003253915697842628,-0.0005054979763819045,0.000388393402379187,5.694993668942638e-05,0.00010956322438186325,-0.00015916754904766106,0.00032741435695033544,-0.0009954930396885839,0.0016410389754570893,0.0002902364515474338,-0.00013792430799854427,0.0008524574025891994,0.00017742693862160986,-0.00035291951150270574,-0.00034115518740369054,0.00013428366075797147,0.0002500289599397459],[6.452144785495398e-05,4.57547126734953e-05,0.00043566078840464174,0.00010931835242024036,-0.0004691889275390266,-0.0006159969310814002,0.0008284221326656636,5.01292198721884e-05,1.74194956870724e-05,0.00027689867221920096,-0.0002191284601995433,0.00034599115650454194,0.00043242145690271754,-0.00011528158992833647,-0.00011287514179853532,0.00014422211084834494,-4.458370434896808e-06],[-0.00012801250974135827,0.000437890542944632,-0.000287613284588684,-0.0009652546157018282,0.0004097523396145469,0.0003424580055832868,-0.00047941185790846303,-9.165715111620701e-05,0.00029280738489008667,-0.0002216508819792069,-0.00033007000122898806,0.00023494429669969612,8.91068829801295e-05,5.9999388412459584e-05,-0.0002488173752762421,-0.00019022289485733478,-0.0005240162273563724],[-0.0002569283787324526,-0.00022235628341289956,-0.00013987277162860645,-7.430741011740175e-05,-0.000561291600558609,0.0005159573055847319,-0.00021422443991333287,3.8621583309895925e-05,0.00020221868215546302,-0.0004453946143113741,-0.00035081837655996385,-0.0001375042899787176,4.752866874963554e-05,-0.00011345978829085541,0.0002252834000692309,-6.059286484773522e-05,-3.766899726702476e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.37046798224144417,-0.011977203351917563,0.0007881070377904762,0.0006295818822358968,0.0027515039878117935,-0.00015566819601508646,-0.000643967258183265,-0.0009492646898526936],[-7.73336239152172e-05,-0.00023352407663391564,0.0004913837321675844,0.00011703949179798462,-0.0018398505248734785,0.0012431918009265053,-0.012545537365226409,-0.05764376732041096,0.2518584106631977,0.013221497065743158,0.03923139879480215,-2.3580410563197956e-06,-0.0015043595199880477,0.0010862209360136613,-0.000707791498391463,-0.0002099190461160782,-0.0003179916249982405],[3.9642096578793354e-05,-0.0007430107382478513,-0.00020942727020896023,-0.0006734838950184102,0.002389403929202573,0.0005877478984579534,0.019230694176067757,-0.009995731562587509,0.022706568189923677,0.01792604801741136,0.029783021534435426,-0.0030157940256571847,0.0006317309502577808,0.0010381049597337406,0.0016196467505770887,-0.00040828948069921334,0.00027343333228775185],[-0.0003607307538022218,8.694799322087147e-06,-0.0006007448932885025,0.0005362048196445812,6.020585880619285e-05,-0.0005835292438293011,0.0022299319787906246,0.0022971164911226283,0.003800083856325869,-0.0009388063217757054,0.001976180835774165,-0.004440503560365128,0.0006830317060069843,0.0005012585960173401,-0.00017583842539229002,-0.0003460282970835158,-1.0512649136655653e-05],[3.277754239032005e-05,5.043243303257786e-05,3.186609894879974e-05,-0.00010418973016717094,-9.32695414982791e-05,0.0007773020631455963,0.000708990302902091,0.00048638495031047254,0.0010446840526765944,0.00021328301170866527,-0.0008983819895078849,0.0008596219264739963,0.0007059995631847059,-0.00013668590854627754,-0.00015828282429304377,-0.0007701657246400663,0.00021082483953998633],[-0.00040054144846013196,-9.943372807075812e-05,-0.00026573900972730086,-2.825073313396016e-05,0.0005094815241971409,-0.00016867206964826657,0.0006001015418052313,-0.00032295649519015776,-5.113519803472427e-05,0.001279521132710789,-0.00046371469941806963,0.000632041028859714,-0.00022260058707116367,-0.00010068071906202165,0.00016631285873392525,-0.00011927943297087357,0.0003162102999405189],[0.00011318774463975043,-0.00028224403036027383,-9.011435452356186e-05,0.0001293156185297529,0.00015248066199416332,-0.00020962819464021958,0.00035228648512694176,-0.0005124463386190156,-0.0006622541746674573,0.001257456090382868,-0.0006079979120811716,0.0005100026341292471,-8.970467542897173e-06,0.00033285672224848457,-0.0001400020993834401,-2.154368643832708e-05,8.594746457426848e-05],[-0.0004401450916303527,0.0011106094815005855,-0.00015346153442276147,-0.0003605578648396111,0.00010488844082259116,-0.00022569081966758428,-0.0006567802516808527,0.00042459314169421205,-0.0009664562045665398,-0.0005076331643630722,-3.630697390323634e-05,0.0005053013703588916,-0.0002864972683034328,0.00026742193685643504,-3.902944157588246e-05,-2.9393444667185856e-05,-0.00041760300818456664],[3.461001768132182e-05,-0.00047051292823925507,0.00032197081953848166,-0.00015038709196266378,0.00024346962302285256,6.140462972050977e-05,0.00016390902231137842,-0.00028270504739731726,0.0007972681044415603,0.00030763485455557056,-2.3664737703887525e-05,-0.00015538472802493502,5.679818486771823e-05,-0.00012136689104039125,2.795631944463383e-05,-2.0357462803379036e-05,-8.876751248099312e-05]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
