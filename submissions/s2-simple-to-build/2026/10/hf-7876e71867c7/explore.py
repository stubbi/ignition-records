# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-7876e71867c7 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-7876e71867c7")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-7876e71867c7","handle":"hf:MehmetAkifOltulu","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.6812464111005754,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.060403566380191266,-0.005315155985725282,-0.0025943317570784117,-0.0008160662340074348,-0.0008569153957546253,-0.0004239462018369038,-0.00017628949083639957,-9.322583816701392e-05],[-0.00013181251206835078,-0.00017738479607140297,-0.0003754207826118289,-0.0004955143528410449,-0.0005185289908719949,-0.001512420670217624,-0.00020585988312216816,-0.0026754100713663243,0.13026610622421386,-0.08641080913386072,-0.0004260969782726376,0.0003962201737132097,7.654272250048265e-05,0.00037640059153218867,0.00030315098115817036,9.059455757427643e-05,3.854548630488461e-05],[-2.003417625357101e-05,-0.00013036865471160897,-9.789458886176775e-05,-2.8855763874594818e-05,-0.0004187015528211809,0.0003839478987455,-0.0008785658659615041,0.003151428521737041,-0.0030657661122938944,0.008158438418871448,0.0037375255451248283,0.0016708136019753163,-0.00017528497067053578,-0.0002640779969002165,-7.371868617447114e-05,-0.00011229231827057235,-3.1243322265630135e-05],[-5.7411583818631585e-05,-7.801751043007948e-05,-0.00013562662840912752,-4.7953050034135526e-05,-6.639709189698374e-05,2.1710201911372805e-05,-0.0009794338469124734,0.002235611906014522,-0.0021970514298563556,0.0038734958372371882,-0.005694841868416473,-8.942049921475316e-05,8.612634284959498e-05,0.00014303549585994259,-0.000179510796974014,-4.4849757575474883e-05,-1.6798005809701736e-05],[1.5240825541171862e-05,-2.4649297514895607e-05,-7.67516711308511e-05,-0.0001440321311413162,-0.00010446926641790745,-0.0004391055557366152,0.0003010169225814285,-0.0005737820869235711,-0.001463258864050867,-0.0008760777207427138,0.0015833630346631616,0.00011430586308445931,-0.0002250903386968663,0.0004542891764294483,0.00010357712078667628,1.883698762804416e-05,3.540167917250406e-05],[1.9128706432466568e-05,-2.7658214170355423e-05,5.612543121187665e-06,-3.109851379212093e-05,-6.494806644316294e-05,5.2680026298835665e-05,6.579704882947876e-05,0.0002622995709463664,0.00014451112491145358,-0.0008791922945615405,-0.0003769192492101533,0.00014324972025987786,0.00037173661276067863,-3.439283552270971e-05,-2.8161756988210658e-05,5.383264624072109e-05,-3.792361767808789e-05],[-5.328673970068285e-06,-9.408601982450943e-06,2.5539757686321117e-06,3.265828122847206e-05,2.4487605624938645e-05,-1.4864628439510692e-05,9.858815804717692e-05,8.710504002924987e-05,0.0001205795808300985,-5.3705407201956204e-05,8.479939616758317e-05,8.683321588961753e-05,-0.00034242754735256195,-6.219532333701542e-05,-0.00011922939510218817,-7.784446840268176e-05,-1.285716788650808e-05],[-1.8770190397961586e-06,1.5050784484362724e-05,-4.761918090565151e-06,2.1907651765694745e-05,2.4478529481080855e-05,4.997004493080297e-05,-1.4194734158296962e-05,4.554358148579618e-05,4.253773442514683e-05,-1.8962314052546564e-05,-0.00012910100424841822,6.819147554563302e-05,7.537589293214713e-06,-6.185409726647723e-05,-3.3988993184578607e-05,-4.206889223491414e-05,-7.871423315735333e-06],[-3.9051594155697697e-07,8.643168918582635e-06,-1.3411375280671474e-05,1.5219939700565695e-05,1.2121728009910676e-05,-1.4464064474641479e-05,2.677396468932983e-06,-2.2797125055756178e-05,9.609323019358058e-06,2.4867387249863806e-05,1.6687231666792264e-05,-1.3570226083180653e-05,8.106898101342067e-07,-2.1828881900369594e-05,-2.59189865747164e-06,-2.7549869492329143e-05,-2.274345578624948e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.17893043671619244,-0.0011349188543082233,-0.004508909045317329,-0.000489545119605793,-0.0003697089153350125,-0.00017287487790201353,-0.0001342054292690684,-0.00011705490524111965],[-6.370572758301864e-05,-6.620496221750831e-05,-0.00024517769926728303,-0.00020945420428813527,0.00016010275918259973,-0.0003566676806325546,0.0015876500655088689,-0.00574038902852393,0.12649600444120476,0.07897521222500119,-0.00296050544066551,-0.00023519922418268057,-0.0002510535298377637,-0.0002867062257199754,6.172670886582886e-06,-4.9441314596123e-05,3.424908122470432e-05],[7.583761059784655e-05,-1.2119875123728018e-07,1.3605038702431201e-05,0.00025584384027525406,8.435811441995938e-05,0.001169857448446938,0.0005347046321864668,0.004601809375824062,0.008392422421902596,0.0032056009245689772,-0.007563685960319662,-0.0007107776991899449,-0.0003616746921971401,0.00028091416455030014,9.934638156047689e-05,2.8064512475413093e-05,-6.639438618945726e-05],[1.6450324893519277e-05,4.678517934162665e-06,2.2694686616788694e-05,8.524140932422971e-05,0.0001759168608388697,0.0004894746680547662,-0.0005000127468424046,-0.00011165431114738177,-0.0008911090144907644,-0.0015335642261268185,-0.0004140157763856052,-0.0011074952240093417,0.0010968452968360884,0.0006369642496963426,0.00038479678089605536,8.852459982126457e-05,-3.5504991651966255e-05],[-1.2426182674690136e-05,1.303304802834066e-05,1.4462852971031309e-06,4.694572979414785e-05,-4.8289027498242905e-05,-4.99078207414215e-05,-7.77002115871502e-05,-0.00036389894790852953,-0.00180279544970149,0.0009633940605605869,0.0007121027544376851,0.0008499724760006401,0.0005723552822752406,0.0004903425915979049,0.00025984478382413804,8.230786788511696e-06,-6.603982629890964e-06],[3.160485594280431e-05,9.51672350529438e-06,4.843418480921049e-06,3.628604913768083e-05,1.7673654129711438e-05,9.842743253578919e-05,0.00021110203452564833,-0.00012046043076067974,-0.00019621071853372714,-9.558637873162324e-05,-0.00013447200011049775,-0.0001939335375768633,-5.767446950247575e-06,-0.0001989901069233929,-0.0001656181097154078,-1.470496241543984e-05,3.930821255372524e-06],[2.5607611191508974e-05,-1.2907547435018424e-05,4.409179367442756e-06,4.660754658272336e-05,3.6391312436987704e-05,9.175363049755159e-05,0.0001701432672261466,6.12453168269972e-05,1.710230526729003e-05,5.7184808452708865e-05,0.00015387379573308295,-0.00010117698879239846,-0.00013370080611503496,1.2926906644838967e-05,-8.466139852887202e-05,-1.6743683746987118e-05,-1.3188910686692807e-06],[1.145364139393679e-05,2.102150619092502e-05,6.89516729925648e-06,4.8063189157166104e-05,-1.1293923174868971e-05,3.155580983349758e-05,3.513904747700016e-05,3.61700307944258e-05,-1.9912481570897832e-05,-9.956501300625411e-05,2.16516596248374e-05,9.649694775709038e-05,8.54561237400327e-05,1.0390526665932349e-05,4.648907679291992e-05,4.645242469581994e-05,4.735835293566959e-06],[5.249223606220892e-06,1.839349267451984e-05,5.254968545063913e-06,-7.198455027885647e-08,3.7107291911365002e-06,-5.451435668756622e-06,1.2134897840352744e-05,4.349331848940037e-05,4.6449825194853255e-06,-1.3415703437171501e-05,-1.791916325702996e-05,5.1132323329883305e-05,-1.300068841105922e-05,-3.962363072016312e-06,-1.409441936779649e-06,8.601296259291635e-06,5.671841447295493e-07]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
