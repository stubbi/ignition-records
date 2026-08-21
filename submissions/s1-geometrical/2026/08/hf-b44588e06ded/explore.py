# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-b44588e06ded on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-b44588e06ded")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-b44588e06ded","handle":"hf:DIL","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.9742820892378299,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,-0.026796206210345862,-0.0471663431708413,-0.002147786836552205,-0.002536304839331081,-0.000994570931361834,-0.0006041281402632351,-0.0009865294948232367,-0.0019025373199075897,0.00013156797652977354,-9.107971896853175e-05],[-1.7253513700113066e-05,2.475935477686849e-05,-2.1586485879628598e-06,-2.5558169754070116e-05,0.0004878125240160285,-0.00041318863631685244,-0.0014119447336668669,-0.0007064287965637946,0.0005557870891237756,-0.02252789523758025,0.011284020208876859,0.259053741877383,-0.02372518790584412,-0.012648025717601211,0.00019972549699358598,-0.00041318863631685244,0.0004878125240160285,-2.5558169754070116e-05,-2.1586485879628598e-06,2.475935477686849e-05,-1.7253513700113066e-05],[-1.3466564129884365e-05,5.478990459610745e-06,-8.760205282840343e-05,1.1711779750502766e-06,-0.00018092451150330738,-0.00013878642723330872,-0.0005618193775640696,0.00011322451243417808,-0.0060569716908716875,-0.0032739469111416866,0.009519636485974443,-0.011038664810640558,0.02082467054861314,-0.004761218168926777,0.0009216308447987788,-0.00013878642723330872,-0.00018092451150330738,1.1711779750502766e-06,-8.760205282840343e-05,5.478990459610745e-06,-1.3466564129884365e-05],[2.23316613175186e-06,9.713586050029403e-07,-6.80521771743314e-05,0.00012638345359284038,2.2194053230205713e-05,0.0003189035507413985,-0.0010189079317816409,-0.003531102748591911,0.004780048544529271,0.004847203418831213,-0.0033358537670488382,-0.0007738093129689782,-0.005740309647149238,-0.004311028071900304,0.0006812991113033301,0.0003189035507413985,2.2194053230205713e-05,0.00012638345359284038,-6.80521771743314e-05,9.713586050029403e-07,2.23316613175186e-06],[2.4757987376501622e-05,-3.0520687880668193e-06,4.001753019501972e-05,7.243827837119038e-05,0.00021357851863044251,0.00012607291542017732,0.0010405650843070013,0.0018718000379470481,7.059043456959883e-05,0.002903042028101955,0.002376059552837271,0.0002167193509043397,0.0008379329564785012,0.0020209928894996494,-0.0005740169164256543,0.00012607291542017732,0.00021357851863044251,7.243827837119038e-05,4.001753019501972e-05,-3.0520687880668193e-06,2.4757987376501622e-05],[1.0860791917910758e-05,-1.1480162214999478e-06,-4.027410086525878e-05,8.071852054847934e-05,0.00010442076205759458,0.00021238126692133474,-0.00021621998288648102,0.0004483949454415088,0.00038220096636638716,0.0008153601289138477,3.796896167360418e-05,0.0008153601289138477,0.00038220096636638716,0.0004483949454415088,-0.00021621998288648102,0.00021238126692133474,0.00010442076205759458,8.071852054847934e-05,-4.027410086525878e-05,-1.1480162214999478e-06,1.0860791917910758e-05],[5.22111230894168e-06,-1.6232004877413902e-05,5.8791129130804194e-05,-4.346625337882139e-05,8.709073111063694e-05,-9.038574987527575e-05,0.00021900822780123548,-0.00013879768026605,7.283170163721196e-05,-0.0004220068843393415,0.0004059039343849081,-0.0004220068843393415,7.283170163721196e-05,-0.00013879768026605,0.00021900822780123548,-9.038574987527575e-05,8.709073113063694e-05,-4.346625337882139e-05,5.8791129130804194e-05,-1.6232004877413902e-05,5.22111230894168e-06],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,2e-14,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,2e-14]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.19839609705141473,-0.027908154698599343,0.006940112276150574,0.004192434844019349,-0.002735087019050081,9.545344912976437e-05,0.0010759145539138127,0.0010629407937576567,-0.0013095368500776873,-0.00030601466124028157],[-2.147587311677309e-06,-5.738273044488587e-06,-3.241630223281956e-05,4.070268569069261e-05,-0.00012397412682836674,-8.647813465244645e-05,1.70542890580735e-05,-0.0038908587648782745,0.015819005462582227,0.039993690207637454,-0.0021332010176206544,-0.27001577109940117,0.00421294544738983,0.004156924718561349,-0.0007470525982327182,-8.647813465244645e-05,-0.00012397412682836674,4.070268569069261e-05,-3.241630223281956e-05,-5.738273044488587e-06,-2.147587311677309e-06],[-8.500654521726375e-06,2.286130997988335e-05,-0.00012872945494577428,9.418805481394493e-05,9.449739513617819e-05,0.00039642504173358995,8.534744468964594e-05,0.0005527286598767002,-0.0026070934678411443,-0.0007594802052552347,-0.010253271471912078,0.0020146548272589977,-0.028904870006499366,0.002632446969796526,0.00021850354141898104,0.00039642504173358995,9.449739513617819e-05,9.418805481394493e-05,-0.00012872945494577428,2.286130997988335e-05,-8.500654521726375e-06],[-4.874683183813287e-06,-3.6593622106735956e-07,-3.1212545539193706e-05,7.880994227280558e-05,5.421144867318903e-05,0.0002234322548104981,0.001170175837725002,-0.008146644280210518,-0.006779730310917139,-0.005276718370909786,0.004461141040189004,0.00028227817881082087,0.006720134403377809,-0.0023939433631449685,0.00031921149821191217,0.0002234322548104981,5.421144867318903e-05,7.880994227280558e-05,-3.1212545539193706e-05,-3.6593622106735956e-07,-4.874683183813287e-06],[-3.482367089467162e-05,3.6657523967556454e-05,-6.13691944741361e-05,5.77132137118319e-05,-8.2179923727997e-05,2.696249010508416e-05,-0.0016981831883075775,-0.0016299432818137624,-0.0014221793478597143,0.0006778659071013528,-0.001520509735727195,-0.0012515511515205815,-0.0006955305270954768,-0.0024411024853478163,-0.0020057412236910393,2.696249010508416e-05,-8.2179923727997e-05,5.77132137118319e-05,-6.13691944741361e-05,3.6657523967556454e-05,-3.482367089467162e-05],[9.6530968394761e-06,-1.626856802500415e-05,2.4980413127707115e-06,-3.151805747141438e-05,0.00013515597944143096,-7.9701393708436e-05,-0.00023081804429211494,-0.00015762069623234556,0.0006773332269135782,-0.0003575837390008292,-6.835134178673942e-05,-0.0003575837390008292,0.0006773332269135782,-0.00015762069623234556,-0.00023081804429211494,-7.9701393708436e-05,0.00013515597944143096,-3.151805747141438e-05,2.4980413127707115e-06,-1.626856802500415e-05,9.6530968394761e-06],[1.2254424012886535e-05,-8.166125843381708e-06,5.5926417116138294e-05,-4.0260782487054505e-05,0.0003253045613844913,-7.674743204896255e-05,0.0002973012805445681,7.3110690611812715e-06,0.0011055391320031987,0.0001930750601596646,0.00023289579853741718,0.0001930750601596646,0.0011055391320031987,7.3110690611812715e-06,0.0002973012805445681,-7.674743204896255e-05,0.0003253045613844913,-4.0260782487054505e-05,5.5926417116138294e-05,-8.166125843381708e-06,1.2254424012886535e-05],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
