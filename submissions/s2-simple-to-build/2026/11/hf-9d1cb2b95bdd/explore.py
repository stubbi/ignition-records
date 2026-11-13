# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-9d1cb2b95bdd on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-9d1cb2b95bdd")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-9d1cb2b95bdd","handle":"hf:TennysonM","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.6829237107632032,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.07790003098413245,-0.0073707573055518776,-0.005544549145199347,-0.0019379756418754213,-0.001210997205131955,-2.8731049934099217e-05],[9.324978172948148e-05,0.001401376959341487,0.003113828425456594,0.006617137830355231,-0.005143644416314937,-0.0865832927852288,0.12045889826872092,0.0009586196835602423,0.0030483449480336214,-0.0004617537656047671,-0.0005475441933696458,-0.0008526703150895138,-0.0007171366846240933],[-0.000603867460336974,0.0005602829003111413,-0.0035066039235776385,-0.0017262813069418878,0.008410902232749352,0.007427985524750874,-0.002980973887613699,0.0009016206622973646,-0.00648065790252956,-0.0031166319479237984,-0.0009998250980082022,-0.00037080130930272794,-0.0002898061120011434],[0.00011291408957657556,-0.0005321503978736191,0.000979533784633306,-0.0007797846092115917,-0.0025475280297707413,-0.0036197161058053313,-0.002431070354596365,-0.001756540335163462,0.0011501016200423453,-0.0002257502936624488,-1.3618786498178658e-05,-0.0002475255456366127,5.020406768047724e-05],[-0.0005693301662668685,-0.00016270183571046046,-0.0005652582635243325,-0.0010289970280842522,0.0007508326977077363,-0.0002574611944123336,0.0009019166048126608,0.0013741700989968197,0.00034955724193304935,0.0005858142810673104,0.0001624160117573129,-6.486821853998612e-05,7.667429854484113e-05],[5.580869374471155e-05,0.00023269513195049601,-0.00018566433335065417,0.00012050818320604833,0.0003454354480420349,3.304710661061939e-05,0.00015272270235095525,7.508743658826925e-05,0.0001973363815365991,-0.00017785015063984818,-4.904338780463529e-05,-0.0001177126274319834,-5.998075115485906e-05],[9.618264278979216e-06,-7.529781724890168e-05,5.3758340432473596e-05,-0.00018503050405253092,-0.00011051467844610377,3.0110628182288693e-05,7.72805742567304e-05,-0.00023513359735060588,-0.00011116984087571356,1.6097233724436193e-05,-3.3570941667441355e-05,-3.8387723626634e-05,1.6891424271686456e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.15796976703044557,0.02427033955314285,0.005109870647391069,0.00421810789187892,0.0011464645511373916,5.5453906369674225e-05],[-1.0349436207513956e-06,0.00041664394369379484,0.002779111056334015,0.005952764916239267,0.011726139910263944,-0.07216530936448828,-0.13234052477178576,-0.0031699950782425874,-0.008415670275628872,0.0013579568810791144,0.0009179451136109309,0.0019451538956816576,0.00031404434557346354],[-0.000585145161869452,-0.0014378837556422294,-0.003176849106940306,-0.005711259394547007,0.0011686729322187067,0.003105973629446544,-0.005236504323730725,0.007253764992786376,0.008480626416119174,0.002616317897508663,0.0013804415784663328,0.0007106315057459114,0.00022683925848013048],[0.000228664062722815,0.0005449516104261629,0.0009910200281371415,0.00028629237184220276,-0.0017969467697795424,-0.0006081926744038782,-0.0018332860935464713,-0.00019263388097004217,-0.0010229417997850185,0.0008674224826237638,0.0002123745178395916,0.0003570407273223131,-8.022041739892453e-05],[-0.00010584432533801214,-0.0005172611072155125,-0.0008702418046454527,-0.0006597682033142099,0.00010693712657424907,-0.0009673659793545763,0.0001226901500982131,-0.00011112201200917588,-0.0007826653009053287,-0.0007782088185478208,-3.8135425865220394e-05,-8.58610174803717e-05,-0.00013082510974049392],[-6.71981639046593e-06,0.0001582205999359791,-0.00011757217241506884,-0.00027560002910143944,0.00038422011593964656,-0.0007046636808597089,0.0003221489977335871,-0.00034267368299698687,-0.00016446460153762138,-4.196375419353178e-05,4.277428042742507e-05,7.727141784742144e-05,-1.2002845511017546e-05],[-5.718089608064445e-05,-4.0109201487421235e-05,-0.00011046774928370009,1.921033148748877e-05,3.3397258389371544e-05,-5.526096567783081e-05,0.00020162207409543144,2.478790888964312e-05,-2.219764584603646e-05,-5.444097634564511e-05,8.687737522764685e-05,1.412929729745915e-05,1.4429952325812793e-05]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
