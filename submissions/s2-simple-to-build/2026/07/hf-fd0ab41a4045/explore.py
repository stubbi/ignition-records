# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-fd0ab41a4045 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-fd0ab41a4045")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-fd0ab41a4045","handle":"hf:davidkh","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.6360777421951662,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0000012894436232,0.05872516202760938,-0.004776624616511424,-0.0015868869559600702,-0.0019387945482138129,-0.00013494336805915626,0.00012055715567432485,-0.0001274593023195496],[-0.00042220282632890964,-0.00017739239263475488,-0.0007176462084490298,-0.0009378908618292626,-0.002245830624073375,-0.005440119974629897,0.00506814226213522,0.10819938473876914,-0.06904333543313261,0.005568659412611905,0.002333240610321156,0.0013704573932483714,0.0006774074213556319,0.00047711554979155827,0.00043355135904150324],[-3.1579803872801194e-05,-0.0006382241781476669,-8.639834474596567e-05,-0.001005956874710355,-0.0004321757605519105,-0.0016377077825665402,-0.001117016087485869,-0.0039113742663598045,0.007959079638226988,0.0017355385776404494,0.001288210648391748,-0.0009260070162573489,-0.00038191137076735933,-0.00034241833018605085,-0.00020386904783594557],[2.3076529423917833e-05,-0.0002035122491142592,5.039045089982194e-05,-0.00022443840748621882,-6.287671821570863e-05,9.982804512625216e-05,-0.0025015186217164113,0.001613299511542547,-0.008508856844110967,0.0002492038204091669,-0.0014461445735396107,0.0006336212035393553,-0.0003272097993837888,7.303149977446502e-05,-2.553307171444432e-05],[-4.121845763449047e-05,1.560842731728158e-05,0.0001704233845323518,0.0002856264763134975,-0.0004471124912795245,0.0009984909673487314,0.0005588041321615779,-0.003657257398617132,0.0021051123895336494,-0.0015868007545927632,-0.000309224999630302,-0.000777484935726459,-6.241213423071216e-05,-7.712280132078818e-05,0.00010609751014272574],[-4.652364655565094e-05,0.00010951043206568629,-0.0001993836534359948,4.667999452202408e-05,-6.757137615743477e-05,0.0001861685164201001,0.00036889604191647345,0.001039288860440099,0.0004620452428782437,-0.00011498859162424324,-7.604095522721463e-05,0.00010126367218522344,1.1296617442302015e-05,3.683823156754974e-05,-4.585376803654964e-05],[2.3802724852104663e-05,-8.349174242767078e-05,1.938053839090767e-06,7.409560982433507e-05,-2.6886525161107234e-05,-0.00013755121974879145,0.00024506081647201534,0.00016418635468975657,0.00029711940693380505,-0.0001773554262911936,0.00020042275502168803,5.702148171143773e-05,-1.13949744070904e-05,7.240598699668324e-05,-7.52583361228847e-05],[2.5951133031810888e-05,7.314325175014706e-06,3.610813087364877e-05,-1.878894523821531e-05,5.253978186873214e-05,3.2939953173051905e-05,-0.00017364669610066678,7.507179156584202e-05,-4.044121225171615e-05,-3.743011326628368e-05,-2.0505718622527744e-05,-7.00324000404561e-05,-0.00010790257557670538,-3.5252695921212354e-05,-5.723165220089155e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.17935738458629927,-0.005641583789715313,0.003268241636825519,-0.0018113231066368223,0.00012172109499513343,-0.0006196361009274701,3.656507951930067e-05],[0.0002810521590332154,0.00015752057430735083,0.000329824799178809,0.00017911971598168658,0.0018710914113005436,0.0006721468963768215,0.0030907134683009745,-0.12728639114575707,-0.058386644040310326,0.00409869217991268,-0.0002674083659010754,0.0008364270151967571,0.0001444232410670926,0.0002215927945182093,-8.725296949355313e-05],[-9.734355843528785e-05,0.0003603930263706961,0.0001439496733857123,-0.00010206433412260559,-9.314534425100329e-05,-0.0012874229638732213,-0.002353161244782648,-0.008172523506768566,0.0005634704966637235,0.004807451752464715,-0.0006678817997183562,-0.0009052002507902083,2.7886393886284802e-05,0.00011068667799547013,0.00013246432782338787],[-0.00011232092066021527,3.617610837737873e-05,0.00014197832971410635,-0.0003166174101141153,0.00021118966719911852,-0.0011692535043344532,0.003197362153912415,-0.0016238216945787284,0.006296346737743243,0.0009781212403165334,0.000988809400781187,-0.00016613149409703073,-5.187236036667076e-05,9.87357345650997e-05,7.428864887086565e-05],[-4.348701023964121e-05,5.790736560146913e-05,-0.0002079022340571613,-0.000756445107805435,-0.00019366143484039473,-0.0005690391036491823,-0.0002937149084092435,0.0027982429252988664,0.0008944811835817893,-0.0002580766596462603,-0.0010941492882551571,-0.000358293854112229,0.00013821949433078773,0.00021952308154446395,0.00012021788043773393],[8.300445453647867e-06,-0.00014249446065876502,9.179465924167723e-06,-0.00011902681145689527,0.00024384682903036956,-0.00025067077547557426,0.00022711462520705295,-8.732332215698839e-05,-0.0014178561827302393,-0.0015296769541474208,0.0003210073821536458,-0.00022174704815549126,0.00029116884161054944,1.4841839108179083e-05,3.944137836798841e-05],[-2.806848484173429e-05,6.327384460343074e-06,0.00014763403503640014,-1.0374267361935447e-05,5.394902287147034e-05,5.4302998050926236e-05,-0.00020465376237332122,-9.012735675978183e-05,-0.0006708635457848552,0.00030880139588622526,0.0003001260378306361,0.00023690481430797068,0.0001142290027758258,4.7905772532118025e-05,2.0169192580017806e-05],[-2.012279789699094e-05,-3.0157451423521894e-05,-1.8401146103219555e-05,-0.00010241862818206807,-8.346167017003898e-05,-0.00017816920940824093,-8.074045611511289e-05,9.816891520038699e-05,8.919033955964893e-05,0.000308974939739028,0.00023272397770829627,-4.88076814847131e-05,9.079978922236033e-05,5.286446840784752e-05,0.00011258534857512399]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
