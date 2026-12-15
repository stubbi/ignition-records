# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-b0cbdbf7ab9d on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-b0cbdbf7ab9d")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-b0cbdbf7ab9d","handle":"hf:Bi Tian (Jack) Yuan","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.6947158840109533,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0000000000000004,-0.05726087883493422,-0.0025106238014477927,0.0027539667152084563,-0.0003626344344185192,0.0005649060768143598,0.00021994471194545603,0.0001221891966630318,6.248928649701377e-07],[5.291084842569913e-07,-1.0103229029805703e-05,-0.0007680860717510306,0.00033426637763224926,-0.003112755148080611,0.002004969131194678,0.002535895574016687,0.010769259765182268,0.1328196380489301,0.06567663286281165,-0.014356932980238782,-0.00011498502301364166,0.0025335913723492404,7.457800389078834e-05,-9.76382622355339e-05,-0.00010680550848511078,-7.8173923255941e-07],[4.3280105630148833e-07,-1.542857535999755e-05,-0.0005033699353113,0.0008920802886593457,0.00018780946000490886,-0.00013403091032697576,-0.004283313484024529,-0.009942237845350303,-0.008129188234921333,-0.0073239121064468055,0.010699896957509081,-0.0036228962955249214,-0.0006971231120444354,-0.0016010080035014052,-5.1512444729318914e-05,-5.585441595108332e-05,3.158302957970439e-07],[-9.282610942244683e-08,8.531996018753148e-06,-0.00014156251594417055,0.000756722410395916,3.855216889080337e-06,0.002396021911958132,0.0006563559308459971,-0.001754063587856362,0.0022939788934023615,0.0007321739657250108,-0.0018582377143349371,0.0016041054931368757,0.0010225350898343311,0.000623806869341662,0.0004282985291605481,0.0001196502847938315,-1.2234402590518873e-07],[2.00494759517462e-08,5.649361419503415e-05,0.0001706742044193123,1.00802905172148e-05,-0.0010199800625331113,-0.000498652916411295,-0.0008968988843460065,-0.0008570950678292533,-0.0007409819314421823,0.0016950437126631928,0.0013100802369227654,0.001025326869884622,-0.00020437523570193434,0.00014299578982808839,-0.0003257007130153396,-4.173040964322201e-05,1.2071882811000078e-07],[-3.82013763518257e-08,5.272257858180208e-05,3.0641618321079315e-05,0.00012260065595903755,0.00011837416323572056,0.00015952772332890702,-0.00011414409861760922,0.0002817963808974687,-0.00014170354006622917,-9.010796806971442e-05,-8.55838657927859e-05,-1.958010166853624e-05,-0.0002157784968737334,0.00018945806468629887,-1.944782779485256e-05,4.866487721163636e-05,-4.2237407324254546e-08],[-1.3643602345318596e-08,-2.4740632419493154e-05,-7.50570864097313e-06,5.914249524948622e-05,4.6348858363332504e-05,0.00015093955228162112,1.802818813457253e-05,4.205236479907943e-05,-0.0001892650591558729,-0.00031355164083364355,-0.00020513802491366182,-5.710967383180001e-05,0.00029229972422200576,-3.299505006469947e-05,-1.5742032714974257e-05,4.958231607149456e-06,-3.8614235931570875e-08],[2.2096306345791115e-08,1.7192476625434535e-05,1.20987624322699e-06,9.928098981492553e-06,1.5663629226432863e-06,-1.9338004340584993e-05,3.252206729573025e-06,7.82121833618683e-05,6.53264123133919e-05,-2.7210992920712066e-05,-3.162028840462347e-05,-4.471768533155743e-05,3.2028196746934844e-05,-5.625487707186169e-05,3.638095075723447e-05,-1.6873778138856755e-05,6.645457592852665e-10],[3.0088676734824138e-09,6.984786057731037e-09,2.0956382731747672e-08,-1.0051911547608718e-07,8.670087921679626e-08,-2.1376570696121413e-07,8.980265174960042e-09,2.0419083959670973e-07,1.2771834169364084e-07,-2.521082117604792e-08,2.412133378916867e-07,-9.971933298432894e-08,-8.80720930482712e-09,-1.3797501442158417e-08,-2.7188565196435996e-08,-2.7682817390650342e-09,2.5492269077155742e-08]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.20959867916228256,0.00844809752503669,0.005444721330582019,0.0016432102677949336,0.0003760845134793411,0.00029045008831625675,0.00013959311885529358,-2.3095285638282676e-07],[3.2040961839249695e-07,2.9309945290280588e-05,-0.00042049519096542035,0.0019859439754973843,-0.002860100018324376,0.008241509324171146,0.002187908846380533,0.013980426807517491,0.11083364714909351,-0.07803329815569267,0.009215221730595628,-0.0031078297624245643,0.001276706327877159,-0.0012256453657715051,0.000517714181660599,-3.724452443745667e-05,4.97947887425983e-07],[-1.279289340925804e-07,-7.94697049618633e-05,-0.0002543013929047514,0.0008748876064492258,-0.0016375934881525905,-0.001091985267058129,-0.0021713884005783624,-0.007198657059995414,0.012677440459593053,-0.0031806847788978625,-0.0009659116878787165,-0.0013087249599139435,0.0010394163122586517,-0.0005971109652629906,0.0003131368895030017,-1.9371838374265882e-05,2.9287182196457305e-07],[1.3978086594093855e-07,2.630738656557579e-05,9.452930269943617e-05,0.000726770247589173,-0.0002392804841033481,0.0015168183562999462,-0.0019323604539895113,-0.0012101536205594316,0.002574404578121618,0.0015440098216288715,0.0003466016198121587,-0.00014222899335270198,-0.00016927386351634947,0.0004398472748093858,3.9169396706463954e-05,2.5383476284817715e-05,-6.161497984132974e-08],[-4.094590337341332e-08,-3.3163736046115713e-05,1.932702206098716e-05,-0.00010572580597158732,-0.0007076071418114744,0.00018608919707743707,-0.0006334920779546273,-0.001109221813795397,-0.0009155651214790039,-0.0003629974441898023,-0.0010260697329676747,0.0010962644600023253,-0.00044808004633593715,-0.00017467718986822906,-6.8620730304085745e-06,2.8110728448225975e-05,-6.325868979146125e-08],[3.82405564543636e-08,5.374106168170455e-06,0.00011061545795387942,9.927239434321023e-05,2.3028941984516465e-05,-0.00012739071589966178,0.0002926252121058114,0.0002051396311114794,-0.000893025732518804,0.0003518805050379758,-9.302356781742404e-05,5.278403756737252e-05,-0.00015696087195582044,0.00011810740076247789,7.472570260488244e-05,1.0871249220172799e-05,-2.9001116053111312e-08],[-3.981906436334747e-08,-4.3751340484994354e-05,4.0517249442057245e-05,4.4661025006774735e-06,1.7927281999329486e-05,-0.00015921365349733988,-8.74973971542853e-05,0.00011048596018822595,-0.00034111995908182044,1.448232940504352e-05,0.00012084986305490961,7.098223176267228e-05,-0.0001075415630565296,7.072857074776481e-05,-1.4368008822488847e-05,1.2143278652782217e-05,1.3456471138667968e-08],[-3.160403692858115e-08,-4.2482454306826713e-07,2.3287012612083957e-05,2.9113831110956987e-05,-6.475810676746574e-06,-2.796871467924331e-05,5.372152377547562e-05,6.889302681533426e-05,9.082638963352198e-05,-2.8278849547904212e-05,-1.4566864769994156e-05,-2.6613686894525902e-05,3.231564503210067e-05,4.4151326061900825e-05,1.3553639850115607e-05,1.2336433316849912e-05,1.924576938425861e-08],[-2.9801082903264854e-08,-3.163468303706278e-09,4.256347289306117e-08,3.293469809479329e-08,3.759945742915915e-08,3.81557552472957e-08,-3.8302998651019104e-07,5.884879729249685e-08,-1.4190591635807183e-08,-2.9015678905886085e-07,-1.2250897371666228e-07,6.881777073673116e-10,3.313529040086115e-08,8.280875703793915e-08,4.764678535637926e-08,-1.530867500911518e-08,4.8579675342555095e-09]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
