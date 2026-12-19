# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-21388d51a80b on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-21388d51a80b")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-21388d51a80b","handle":"hf:Bi Tian (Jack) Yuan","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.700080959602478,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0000000000000004,-0.058819195098551325,-0.0015305214130137427,0.002546584538363708,-0.00023322528743391607,0.00053851895758256,0.0002687522425008405,0.0001698049818497897,6.754875605388579e-07],[5.750851099788801e-07,1.015695214920847e-06,-0.0009590762912424895,0.00021528470085254337,-0.0030351777926305493,0.0019097090697989556,0.0027853725252488773,0.011009119482236072,0.13321154116502157,0.06629707788559457,-0.014376714441450892,-4.362989695337914e-05,0.0025931242281871498,0.00015826948959379367,-0.00010041230873242922,-0.00010397150931496334,-8.546918186387069e-07],[4.73689868196696e-07,-3.680400862170366e-05,-0.0005371973802830836,0.0009266521339436726,0.00015498645362894766,-6.95360614398384e-05,-0.0042570677598201484,-0.010455553812194832,-0.008291019109082679,-0.0072246023058211125,0.01089310682665326,-0.0035682758575264757,-0.0007783734091423802,-0.0016127759212251581,-7.932281000472076e-05,-9.086868657591481e-05,3.4428065696843607e-07],[-9.891758389652798e-08,-1.8289347458220694e-05,-0.00014698884874512634,0.0008919072851242737,-2.1828784688988054e-05,0.0024696992656543177,0.000716111449461686,-0.0017746518925704396,0.0026384445285645526,0.0008772762356276969,-0.001738060364923818,0.0016359470654178497,0.001085179227242382,0.0006104472419022649,0.000440390884092863,0.0001399895217120956,-1.3414907072936518e-07],[2.1999436060332903e-08,7.698959146925948e-05,0.00015914293205244486,2.1923953600494816e-05,-0.0010179807733365364,-0.00048178395527891685,-0.000813881076464069,-0.0009627288151050372,-0.0007548775795502736,0.0018919232344845498,0.0014394862469095978,0.0011717603079121452,-0.00024285793894596525,0.00014939496400470938,-0.00033806818164481916,-5.643826553416682e-05,1.3142929654072206e-07],[-3.989351489164142e-08,4.141935206970569e-05,1.9442294127520504e-05,0.00016331306026981678,8.748190984113467e-05,0.00012262026699873306,-2.1207329175858462e-05,0.00025086901349874664,-0.00021232918080127977,-0.00012938844978301116,-6.567414934436685e-05,-4.351367663701616e-05,-0.00026297085795640705,0.00020921644354949097,-1.8233845299526562e-05,6.942785262510568e-05,-4.65661808423327e-08],[-1.554481174188489e-08,-4.694404054475764e-05,-1.1858805973810197e-05,0.00010502238865049009,6.207083765751322e-05,0.00013585408828449162,-4.068684875970648e-05,-5.213163921274296e-05,-0.00020113896868188515,-0.00033192883802920993,-0.00022160266287711265,-0.00010484975775642544,0.0003471851352648339,-2.5805645606562495e-05,-1.6350481900830842e-05,1.5376330732199517e-05,-4.182700850717656e-08],[2.3890408406116473e-08,2.112923418827362e-05,1.848668872632691e-05,1.8089332545756708e-05,-2.8781522971106675e-05,-3.1702686801833954e-05,3.6064152599204896e-06,4.702856197228362e-05,9.012573587318617e-06,-5.576085026121303e-05,-5.4582172438731277e-05,-5.105902483538783e-05,3.564471111322301e-05,-8.827262618301134e-05,4.5356612847759e-05,-1.1643470781479222e-05,7.570673017049609e-10],[3.1512842590641674e-09,7.937311571676681e-09,2.2157951681752434e-08,-1.0862586107434863e-07,9.352018621544175e-08,-2.3230037382379855e-07,1.0185755623157663e-08,2.1947309619071495e-07,1.4004720063589524e-07,-3.119906902625164e-08,2.6099547603320694e-07,-1.0843403970577134e-07,-8.655807643975313e-09,-1.499844772489044e-08,-2.9419831424556237e-08,-2.7124856157410116e-09,2.7427286224436186e-08]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.20779561444002442,0.007882889895471576,0.0054072817325686,0.0017281911158493859,0.00029769485430241184,0.0003863881263904051,0.00010455786361787775,-2.6290119983657867e-07],[3.46881503126846e-07,2.216768911673119e-05,-0.0005244829166862674,0.002198677075248994,-0.0030122564256969296,0.00816841741512923,0.002107458183480058,0.013498817740771307,0.11104233051305332,-0.07839380459001415,0.009071074224281224,-0.0029004839732191916,0.0013846680760616814,-0.0013065145440643406,0.0005520717180721814,-6.823296715750326e-05,5.427766129236598e-07],[-1.4530043913173995e-07,-7.894485891297579e-05,-0.0002264366253752659,0.0009245044255895096,-0.0016323528799917708,-0.0010802120308558507,-0.00233266417555953,-0.007703815109511936,0.012995932158228408,-0.0029093614123384165,-0.001141914076994141,-0.0012805020604995888,0.0010354429677230442,-0.0005712600377687021,0.0002983459390019142,-2.1825283335895765e-06,3.227077547636419e-07],[1.496454631146848e-07,3.860000945037813e-05,8.934335744860999e-05,0.0008574174889211392,-0.0003885091255856897,0.0017650283006698446,-0.0019873148958561566,-0.0010473972168586498,0.002702893952716959,0.0012970993452397427,0.00019966873757464571,-5.6767877229871955e-05,-0.00019245569692044257,0.0004523003679583108,2.5574070559643194e-05,2.5692016498709873e-05,-6.834792128771617e-08],[-4.3043686417865544e-08,-4.273117913602983e-05,-1.7739391650545952e-05,-0.00010047158719575663,-0.0007215511381693583,0.00026504919245961015,-0.0007457680966657391,-0.001262459772187209,-0.0009968823656933575,-4.232364262695026e-05,-0.0009808556048956812,0.0010419173033311714,-0.00046967133725652746,-0.00013499271815314954,-3.062718119212819e-05,4.6942759546773505e-05,-6.992577569830144e-08],[4.248789133607231e-08,1.0719330443949233e-06,0.0001137531432148209,7.641735055100498e-05,4.0100748701458934e-06,-7.662924927018543e-05,0.0003322298493784945,0.00018974715954702472,-0.0009911217816648591,0.00036467559566660313,-0.00019617229400017546,0.00012286603023044603,-0.00020000778214018724,0.00012430808332083323,7.730121238066936e-05,6.214555787668591e-06,-3.1271132593311625e-08],[-4.290503654022526e-08,-3.8543418529577e-05,3.542156658470738e-05,9.763963531262472e-06,2.6351560677559958e-05,-0.0001396727022445712,-0.00017070160276833437,0.00013952021771664028,-0.0003508735710122563,-0.00012080845289572857,0.00016884978860414848,7.03384255203684e-05,-0.00015523722240245872,8.532287299676393e-05,-2.1580579141088015e-05,2.0097724069186577e-05,1.4562481670664517e-08],[-3.463122473452322e-08,1.0269843298778565e-05,-8.276585558351332e-06,2.8876777909264012e-05,-1.5420387959846548e-05,-4.274493211600863e-05,3.498475716242523e-05,9.033276519784834e-05,9.583400012570188e-05,-2.311235922445033e-05,-5.389094408938854e-06,-6.241347876657595e-05,5.430088001789728e-05,5.3477510486800824e-05,1.8303793989241966e-05,2.455739830953901e-05,2.0996733770318394e-08],[-3.271949773049269e-08,-3.50452359456916e-09,4.661587544326478e-08,3.665893299924961e-08,4.115555373370654e-08,4.136129464473996e-08,-4.1596543059197833e-07,6.382961926761343e-08,-1.2887654521815125e-08,-3.1500083016748604e-07,-1.3523753587442019e-07,-1.4247596563116803e-09,3.56115735631073e-08,9.011702399546212e-08,5.16590758987524e-08,-1.6421667741291845e-08,5.330684068862444e-09]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
