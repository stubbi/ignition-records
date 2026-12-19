# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-f0b6b849df92 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-f0b6b849df92")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-f0b6b849df92","handle":"hf:AsterQ3","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.6328925069250844,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.05872316146417695,-0.004797171867716519,-0.001583412305597363,-0.0019395253952738695,-0.00013476760162294517,0.00011967126860656628,-0.0001272910273484991],[-0.0004231869801128473,-0.00017778344127279382,-0.0007202392829183611,-0.0009432378084660391,-0.002256141778466241,-0.005449931997278838,0.005092012096420326,0.10867695777990675,-0.06937799347544635,0.00559217537360865,0.0023516298259226073,0.0013764317598608568,0.0006780306997868913,0.0004784683419630293,0.0004345394394641626],[-3.1662017159442984e-05,-0.0006395918873594606,-8.691079569213666e-05,-0.0010091139373101948,-0.0004396846173408833,-0.001645600950790576,-0.001123813865646192,-0.003921422678480755,0.00800407531825506,0.0017380508856185825,0.001291061067471018,-0.0009293499195668247,-0.0003823570537409564,-0.00034344431752685224,-0.00020433879713185275],[2.3029797011045892e-05,-0.00020394470907635393,5.050298959708481e-05,-0.00022517546681203408,-6.224961108478994e-05,9.998429913032786e-05,-0.0025030823877876763,0.0016024710966402,-0.008519197653198083,0.0002480347815218165,-0.0014538514183653978,0.0006371733841743404,-0.0003278313628834642,7.351893232036399e-05,-2.562893239559456e-05],[-4.134867888781772e-05,1.561856738111304e-05,0.00017095599316310076,0.0002858907797939613,-0.0004477685278272999,0.000999408762685707,0.0005628434577882549,-0.0036644113679323953,0.0021066123721049457,-0.0015878976994955776,-0.00031123329835846424,-0.0007787366512237973,-6.226263903774928e-05,-7.75581498283225e-05,0.00010634767258256994],[-4.66189868702475e-05,0.0001097736598825303,-0.00019989108300572867,4.6510475922551945e-05,-6.752813427269883e-05,0.00018669020391317933,0.00036930837888469976,0.0010419914147162114,0.00046218529377682675,-0.00011561334690868603,-7.507016909322388e-05,0.00010082211039596729,1.072677395380683e-05,3.711401695625782e-05,-4.587940325387404e-05],[2.3784715635190834e-05,-8.377632386522708e-05,1.842160754506968e-06,7.425652656922596e-05,-2.714578318438859e-05,-0.00013780121355145877,0.00024555474730642186,0.0001647022159990513,0.0002977012742681702,-0.0001777454730841715,0.00020063247813624843,5.706131947880862e-05,-1.1262721295342739e-05,7.249586498770873e-05,-7.544146364509374e-05],[2.6001899840809437e-05,7.342657232229033e-06,3.620670807836477e-05,-1.8826047294845356e-05,5.264567238739306e-05,3.304303862956347e-05,-0.00017404444326079218,7.507795578827719e-05,-4.0607336226788374e-05,-3.7429325058724583e-05,-2.0542498619317745e-05,-7.00936947359871e-05,-0.00010810460425191629,-3.5427716959213256e-05,-5.7325637128584324e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.1792937140307377,-0.005655766399083204,0.0032642676693032187,-0.0018129963882324053,0.00012231377250751998,-0.0006189431031069869,3.663506012334993e-05],[0.00028169646582629877,0.00015781381057231988,0.0003310724362843919,0.00018092946660807125,0.0018823366496864744,0.0006584243950391805,0.003084232776689735,-0.12787535096188252,-0.05865219418696215,0.0041377877751376056,-0.0002664030911907322,0.000838273046850721,0.00014458981504284485,0.00022247558839391757,-8.739650858478751e-05],[-9.75926746231665e-05,0.0003611293451279631,0.00014430024619492223,-0.00010263862161353436,-9.041852884776708e-05,-0.00129087559034919,-0.0023612520131366275,-0.00822454710240226,0.0005610491920862165,0.004825335117016787,-0.0006689705306935583,-0.0009083964098577031,2.775363345100059e-05,0.00011086529259804673,0.00013272976880953998],[-0.00011268415617593728,3.623257052775158e-05,0.00014230198137808433,-0.0003173684203168347,0.00021262014906033147,-0.001175166884566372,0.003203495888471367,-0.00162427639385181,0.006319944443883001,0.0009695806878187346,0.0009898932563373918,-0.00016666735490411433,-5.21971670766355e-05,9.906110729687839e-05,7.449462157002598e-05],[-4.356944094502503e-05,5.800752467185523e-05,-0.0002085344971330142,-0.0007585619274477562,-0.000194527192351498,-0.0005701206970670803,-0.00029409981831198987,0.002805789136889728,0.0008978465545715288,-0.00026179116340618777,-0.0010963625779673045,-0.0003575462813059247,0.00013853959030606358,0.00022003545282876991,0.00012063303159594554],[8.310846008548493e-06,-0.00014278973623405063,9.249849819360916e-06,-0.00011906566052823427,0.0002443971376694737,-0.0002512872561143441,0.00022766328099650538,-8.693044536833479e-05,-0.0014207324904263229,-0.0015319803683555063,0.0003222149578578469,-0.0002222808634537756,0.000292086483812665,1.5019349005573884e-05,3.95773963872424e-05],[-2.8107221993467232e-05,6.428164572006557e-06,0.0001480963630989765,-1.0290277961018692e-05,5.4086698740313416e-05,5.434901035468912e-05,-0.0002051595171863526,-9.03838196958908e-05,-0.0006723081440997037,0.00030943205684869665,0.0003008878504189009,0.0002374552050637825,0.00011449224338275008,4.811427403952634e-05,2.0209263176918368e-05],[-2.0145665346791044e-05,-3.0131513516581295e-05,-1.8409181415320764e-05,-0.00010255692542766607,-8.371684797266432e-05,-0.00017856745377592894,-8.090734706107355e-05,9.842759310403794e-05,8.940220432726275e-05,0.00030959320185012525,0.00023337294212816167,-4.886304768768183e-05,9.101289012321648e-05,5.300895599133832e-05,0.00011287700740964451]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
