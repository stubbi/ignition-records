# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-19c2d81d594a on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-19c2d81d594a")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-19c2d81d594a","handle":"hf:tazzouni","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.9668822279288399,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,1.0193077108920685,0.3850279873866627,-0.0023148116825616964,-0.0006407451149843656,-0.0009184732365811436,0.000642132207822552,-0.0002104942301964918],[-0.0010694052077261829,0.0016672851207317988,-0.0005085067449885657,-0.0009224063182602204,0.002941840606619527,-0.08250002358803718,0.2471338908537604,0.08974887966356211,-0.060237577117052125,0.006881578163786679,0.0028405458462012756,-0.0007935310396707126,-9.165422979724474e-05],[0.000656499302094208,-0.0010070581386405412,-0.0020289845141174003,-0.0018442076257237723,0.0026287786743204957,0.019920651750621302,-0.002404247886001071,0.019725460040131433,-0.01591092006063793,0.012030572879356678,-0.005224165227915076,0.00044318917672973894,-0.00011038332391349526],[-5.2928393734226286e-05,-0.00015948051832922515,-0.0004109457366601437,-0.0035210676967763837,-0.0020649961480987806,0.0017881156328314965,0.0023443988381464777,0.0060067887051321305,-0.01323411728036675,-0.00029961385698453635,-0.00030804128511775504,0.0012186843072732759,-0.0004578580516713635],[7.215064249377123e-05,-0.0003285364797072421,0.000369322180671866,-0.0003212038713075494,-0.002192466095723331,-0.001016474860638978,-0.005988549660432787,-0.002213006734339218,0.004581136156459362,0.0022546777393854353,-0.0005411013622856331,-0.0009166057846609082,-1.200931239013208e-05],[0.00011128769558162947,2.179662523837005e-06,0.0007981571906514991,-0.0006258754915543122,0.0011554323660672241,-0.0010541272001012253,-0.0008946434985288042,-0.0011079447889001082,0.0012063888626823243,-0.0019111570101225436,0.0010653947580373828,0.0010493855649144114,-0.00014326768856658768],[-9.116577633987222e-05,0.0002540181197392765,-0.0003019570421946822,0.00037846897370928797,-0.00028355214718470915,0.00013775582214343055,0.00019914671110805946,-0.0008169018582067881,0.0025766994006639933,0.00040195031636711034,-0.0005794504370364222,-0.0009667412530054983,9.252121018985378e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.2932242696179746,0.012146655812385729,0.004107324713368649,-0.0007902824958698235,0.0028242852047976282,-0.002505375438591413],[-0.0006068501070255097,-0.00018389791967412042,0.0005924593842553232,0.0008548381823066736,-0.0024083244308143958,-0.07346566081000565,0.24089820596456746,0.0189753567726273,0.032074838638772515,-0.008009422169664193,-0.0017163798003519198,-0.0007503174567295707,6.673348931321332e-06],[-0.0002124831866307218,0.0002793764189943832,0.00045275577586773654,0.0008401021290886884,0.0071366163417013835,0.011450288954472582,-0.0013981175219816941,0.0239064864376143,0.00358014011896253,-0.01124236445047474,0.004893362108190988,0.0013716802636943631,-0.0009102311493346391],[3.267018867354482e-05,0.0004895884822691139,0.0001862300229489538,-0.00136067270754178,0.0013095039432994557,0.0030622358965472596,0.007939345985913646,0.006371746120257683,-0.009955500918850092,0.0010806233292273838,0.0031138671609262513,-0.0021089533296164433,0.00022427537014877726],[0.00030186752352071424,-0.0003099262606469081,-0.000898084680129668,0.0008407156126462143,-0.001757287775160535,0.0012623479231261756,-0.006059690576107253,0.0018309124668509703,0.0003580775835081296,0.003977333068661023,-0.0010543360618910731,0.0006462768022373173,0.0008985237248197762],[-6.930046982613988e-05,-0.00012705655532604457,0.0002114940937914336,-0.0005516762069271898,0.00024794563347009724,-0.0011340841837227799,-0.001675308491847705,-0.0010424507933253632,0.00013292255595265866,-0.00032733941981753474,0.0003467601990198153,0.00025274929534204555,-0.0006973594117339249],[-0.00017079491790337336,5.8980688830615975e-05,-0.0002789572689227005,-5.121143755143878e-05,-0.00037169562087481224,-0.000537224706208092,-0.0003438515530740345,-0.0014617745591962118,0.0030452193137713115,-0.0001360149753543098,-0.0003888201926582716,-0.0007155588254972548,0.00026991678385829987]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
