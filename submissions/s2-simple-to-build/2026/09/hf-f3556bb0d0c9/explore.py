# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-f3556bb0d0c9 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-f3556bb0d0c9")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-f3556bb0d0c9","handle":"hf:canyon-ant","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.488248800106196,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.9994325594609446,0.004210621530284616,-0.01144818863714814,-0.000866784066279599,-0.00019983526576821526,4.436674837938144e-05,-0.00010076157839900228,-2.7010411374130317e-05],[-2.6287152053451296e-05,-7.06341079514454e-05,-1.951783058572779e-05,0.0005489253583357095,0.0025011915683717852,0.00027982809961543887,-0.05563057440985079,0.11738891928321199,-0.022481293174331358,-0.003165859255321608,-8.856349671488487e-05,5.3235662176290174e-05,8.606369894679955e-05,-2.115408622138395e-05,-1.0391629299422793e-05],[4.517031203699273e-06,1.3163012317811663e-05,-0.00010741656750020588,-0.0004982525823149813,-0.00038187074110464285,-0.0031531216426803027,0.001945321553139138,-0.011644242459852116,0.0005656807537426969,0.0003137153094043292,-4.1899131356972655e-05,6.104617293423148e-05,9.321801223492708e-06,1.4483753511228504e-05,4.69565617259004e-06],[-8.870834308340287e-06,6.908765454753227e-07,4.286211995977026e-05,5.822185056314791e-05,-0.0006185862301523871,-0.0016592964470091044,0.0002755590366931325,0.0021739919468058413,0.0011928324238030046,-0.0003775958685290601,0.0002439012283860951,-6.809318918667268e-06,-8.647025529252154e-06,-1.4135866433783195e-06,-1.9974845209762462e-06],[1.171392345459206e-06,-8.602020608744478e-06,-1.5438591146643352e-05,-6.298494748772705e-05,0.00010527114390903122,0.00015140376744233886,4.209313757544443e-05,-0.0003000894683936186,0.00015732125763198967,5.673310182076784e-05,3.250691347855678e-05,-3.2024564700216808e-06,2.6266333871240713e-06,7.31483440110644e-06,3.03087834923867e-06],[7.485564810538344e-07,2.9299015553391053e-06,-2.0613409624553503e-06,-1.323334632535014e-06,6.039373127402729e-06,-1.5841339124529115e-08,1.8346141452226123e-05,0.00037604115983691576,0.00013361833542673978,-2.781359385135327e-05,-1.6436472413576313e-05,-7.603159630015898e-06,4.011908784895661e-07,1.8524460969064303e-06,9.026603244427969e-07],[-3.8509907781296085e-07,1.70173370937281e-07,1.055550767630678e-06,-4.882423774458552e-07,-6.945401860216875e-07,6.8633705797970626e-06,-5.706166234955712e-06,1.6699304140707164e-05,-2.5266212188540374e-05,-3.38975856798974e-05,-1.1824489845605802e-05,-4.654066354102231e-06,-1.4578710388835494e-06,-5.697324718466492e-07,-2.291531230329827e-07],[5.8582446042335704e-08,-1.9180312219053573e-07,-1.61858516392032e-07,-1.9147549285020757e-07,-6.388860577373641e-07,4.417245419068907e-06,4.702751131084595e-06,-4.990746548193028e-06,-1.6345810238963088e-05,-8.465573205032406e-06,5.129709073805496e-07,-2.167032982078467e-07,-5.010246074538517e-07,-3.697406456719609e-07,-2.325634276526707e-07]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.1192293488422229,0.00957198253988594,-0.0002430731545542503,8.020035325518306e-05,2.2101305789969654e-05,-5.968663405115565e-05,-8.177752800959515e-06],[-4.0999765789584724e-05,2.075319751418744e-05,6.86121564577505e-05,-3.5431929514236977e-05,-0.0003455330775406037,-0.00946038638241634,-0.08405955114040056,-0.11852472665318498,0.016012791796199837,-0.0033190455629564034,0.0001530627111175604,-0.0003762986486451033,-2.8260920362783947e-05,-1.6421874326642486e-05,-2.678370475904995e-07],[1.0225559034064462e-05,-2.1862990485025035e-05,-9.432991923918802e-05,5.172682399001285e-05,0.0007456821266886432,0.006370049546140064,-0.008357050070801264,-0.0030384634642557427,0.0033882981340683893,0.0005908430899648891,-0.0002997524792961094,0.00027487595813455775,1.9033182182982016e-06,2.155122493364583e-05,1.0505898944402175e-05],[2.472524743102433e-06,2.0402995712559874e-05,-1.914519558749914e-05,-0.0002442447305635153,-0.00017719837579369675,0.0005653132396341866,0.0007958280227599043,-0.0005597806850391314,0.0005180450828589041,0.00026710773989366363,-0.0005944792211394239,0.0001290548714782738,-3.538096785022389e-06,4.758582527205553e-06,1.748166447748395e-08],[-3.9230093199274486e-06,-7.981593193350071e-07,2.1331997207078536e-05,0.00010982497132189984,-1.7406051768483776e-05,0.00012816050424703504,-7.608270769646128e-05,0.000303537856242105,9.143741610861685e-05,-7.229944633593279e-05,-4.9838253445991746e-05,9.83195412997356e-05,-1.482410746219347e-06,-4.0102279138849056e-06,-1.8329106837231997e-06],[1.2522968552733204e-06,-3.374073280826497e-06,-2.3421860636532074e-06,1.0196838731730146e-05,-1.6271734143429812e-05,8.031410201983752e-06,7.438129363197306e-05,2.637177316896619e-05,-2.2398274756081935e-05,-3.568974750022118e-05,2.676175782209213e-06,4.1252137302951515e-06,5.0475881936013824e-08,-5.170329769786653e-07,-3.614243570266035e-07],[2.0688421709653649e-07,8.063773422175333e-07,-1.0933169802180972e-06,-8.021984934878067e-07,4.842718674712293e-06,-4.609531657877871e-06,1.0292297696734519e-06,1.5083956782726872e-06,-1.1746731169672512e-05,-3.288369284082312e-06,6.5181444764462494e-06,2.0893068949089475e-06,8.291145751885408e-07,3.297481024955311e-07,7.028928528384176e-08],[-2.0734089741022708e-07,5.133993675934936e-08,2.6647342776083773e-07,-5.040169405175355e-07,9.011692101034437e-07,-1.576703103567639e-06,-3.5365290765011237e-06,-1.9040773493256727e-05,-8.195088478625168e-06,3.2562854472087867e-06,1.9668260978083208e-07,1.5676285122983786e-07,1.0120721238968986e-07,-6.259574359213328e-08,1.6510886650938753e-08]],"n_field_periods":4,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
