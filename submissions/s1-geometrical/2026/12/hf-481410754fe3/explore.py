# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-481410754fe3 on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-481410754fe3")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-481410754fe3","handle":"hf:L","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.9724647421583674,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.32009057797027207,-0.00494453968429039,-0.0010158379922691344,0.00014170255845398662,0.0,0.0],[-4.724426242002941e-05,7.424070871852814e-05,-4.451984614306592e-05,-0.002619758541549499,-0.0019326446127058057,-0.05985048621787989,0.23921815360888368,0.07035159068302427,-0.03414472397013722,-0.0016348390507322519,0.000320872481783311,-8.448257981914634e-06,1.007035669508687e-05],[-0.00018056900650227964,-1.0991321600412423e-05,5.973442396463553e-05,-0.0010123706070625492,0.009080302361837291,-0.00663612569850488,0.012868855594112261,0.025036368969370806,0.0064444188050134564,0.00626677546476024,-0.0007983266019269831,1.33728131729224e-05,-0.0001123925417815994],[-0.00015768577458514808,3.3172489937573306e-05,-0.0004964940035328838,0.0012912670767503318,-0.002703715561556443,0.002737612353320335,-0.003243723826937779,0.0026972559934759516,-0.005957790486637238,0.0006331515347430455,-0.0005684060578293105,0.00013775520940355847,-0.00011809952107306513],[-3.5421101168765055e-05,-8.611106029465359e-05,-4.9194373140653064e-05,-0.00024306593297446845,1.2632260754131012e-06,-0.00018912073319705787,-0.0001249901841159595,-0.00022983236831299362,-0.000517434851296487,0.00019224711804851824,-0.000965137182725873,-4.8004327774466704e-05,-3.361223326923706e-05],[2.8314407257788633e-05,-4.660161886336167e-06,0.00010260488244308599,-0.0002743223152533091,0.0003942641375995612,-0.00037432132792641594,0.00035268558673565305,-0.000282681293379441,0.00021352971720512654,5.058823975766555e-05,-4.9014607290385326e-05,5.203031802060799e-05,-3.708198128715486e-05],[3.352673247517626e-05,-2.954516423226221e-05,9.957937721485843e-05,9.9359096787987e-06,0.00012125281661817908,-0.00013522862153234953,0.00018885465803116335,3.688646730169946e-05,-8.230915705371129e-05,0.00010820409074332369,2.2522185258687818e-05,1.4195776282009843e-05,4.0862822193151625e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.3708951197031417,-0.010313325093545838,0.0008028627195158811,8.731728723274532e-05,0.0,0.0],[2.0087578424183014e-05,-0.00012359479684884308,-0.00025299535306784124,0.002802691932872116,-0.01256643887223668,-0.057698570401572793,0.2507358742385463,0.012556705640612946,0.0343791718149036,0.0006901906072269773,-0.0006877354827381811,3.152062339384821e-05,-8.505868303750995e-05],[6.753907978293306e-05,-0.000159260260909864,0.0008534761971267936,0.0002610834177748354,0.020355184080231417,-0.009776539035412465,0.024207502527390002,0.01851178084495051,0.031330067428584595,-0.002335336078562719,-6.978112256780222e-05,5.1250010958090974e-05,-4.990820745340632e-05],[3.400231393990504e-05,-9.209488888272771e-05,0.0006103665876426007,-0.000886154263674453,0.0018916530416417405,0.0023913659208423936,0.004701723505908912,-0.000263030450783696,0.0033406283804179432,-0.0024479569712593926,0.001095497197462269,-8.020899793822044e-05,9.146612845533519e-05],[-6.295502737535621e-05,4.9722436306399676e-05,0.00028956926074674634,0.00021233267536937666,0.0003144667236694365,0.0002227550568462959,0.0004386865413415341,-0.0003973300189485889,0.00023641396870420267,0.0005822960324948371,0.00027262768161780994,-0.00019136011654889934,4.406437922322125e-05],[-5.6207581260843025e-05,4.5435362978315815e-05,-1.8890851504292478e-05,-0.00019655798091029744,0.00022016046709619425,-3.93394492502778e-05,-3.6264211818129006e-05,-7.651929077129668e-05,8.115682286070176e-05,0.0001506137291218323,-0.00014747887932278084,3.926469098413553e-05,-3.608149957869878e-05],[2.09926025211108e-05,-2.5290844747589425e-05,3.208102807719387e-05,2.118588175158508e-05,-6.007462401174494e-05,-6.232202182215005e-07,-9.62734055388972e-05,0.000257589848068356,-0.00025658249430589986,0.00010676460919143206,-3.7463185200827205e-05,5.7362599543040076e-05,-4.865355498314035e-05]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
