# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-64b35142ff64 on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-64b35142ff64")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-64b35142ff64","handle":"hf:DIL (NA)","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.9714232509998589,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.04022302362166294,-0.0015528412260590377,-0.0012307937690590994,-0.001251707631549973,0.0005790272348384523,0.0019437614954777652,0.00016788704043855786,-0.0002070422750252677,-0.00020749949638746213,-0.0003730476560432133],[3.9984881021738395e-05,-6.210021827299301e-05,-4.747026375142651e-06,7.128117990963439e-06,-7.104132178821359e-05,6.18640885120249e-05,0.00038784001100216215,-3.6311889908215476e-05,0.0059373154678926095,-0.01710736131923804,0.04061590802572843,0.24532731709947408,-0.0050064903823409945,-0.0016627929370273114,-0.00023237417704172455,6.18640885120249e-05,-7.104132178821359e-05,7.128117990963439e-06,-4.747026375142651e-06,-6.210021827299301e-05,3.9984881021738395e-05],[-9.603761553281279e-06,7.482309242611645e-06,-2.892578733143201e-06,-1.2756554398986843e-05,0.0003020252733283531,0.0005798509268930448,-0.0006720502155135346,0.0015058614450088464,-0.00012433551925617148,0.003482465261482645,0.01096896049872543,-0.0025506282456975635,0.006513718779747272,0.0015573870857590903,0.0007440639991625341,0.0005798509268930448,0.0003020252733283531,-1.2756554398986843e-05,-2.892578733143201e-06,7.482309242611645e-06,-9.603761553281279e-06],[2.441363481471772e-06,-4.511416974400305e-06,3.1600749983257486e-05,-3.859885224881006e-05,-4.211760758428003e-05,0.00027752025244127796,-0.0010444993281406318,-0.004064643604438236,8.719478651799604e-05,-0.001755828718796398,-0.0037060920801781916,0.00010475895673477776,0.0002619939881510937,-0.0025767595316560817,0.00024067751604060284,0.00027752025244127796,-4.211760758428003e-05,-3.859885224881006e-05,3.1600749983257486e-05,-4.511416974400305e-06,2.441363481471772e-06],[-2.315738174423236e-05,3.650015842633754e-05,2.1889639437861788e-05,-1.548245649295125e-05,0.0003194140988031377,-4.298641665525065e-05,-0.00018624392628194082,-0.00044245678846182256,0.0003943239690814707,-8.654406903515197e-05,0.002024047074515314,0.00011438594357418414,0.0012941882540261776,0.0005029635240110074,0.0007580815694455054,-4.298641665525065e-05,0.0003194140988031377,-1.548245649295125e-05,2.1889639437861788e-05,3.650015842633754e-05,-2.315738174423236e-05],[9.732999417721813e-06,-1.509399926744135e-05,-4.426281242568056e-05,6.433801127328988e-05,-0.000261066450252197,0.00034513637332979276,0.00011447370547550893,0.0008150428550911232,-0.0006357313932459838,0.0016886001451660371,0.0011075630625971542,0.0016886001451660371,-0.0006357313932459838,0.0008150428550911232,0.00011447370547550893,0.00034513637332979276,-0.000261066450252197,6.433801127328988e-05,-4.426281242568056e-05,-1.509399926744135e-05,9.732999417721813e-06],[-1.4530329825477312e-07,1.9181551643098854e-06,2.5116523970298368e-05,-1.626165246728321e-05,0.00017810242130255802,-1.632271664148808e-05,0.00011515852218603523,-2.6563938174377306e-05,0.0006666234399056318,-0.00021689564383583788,0.0006260715669271842,-0.00021689564383583788,0.0006666234399056318,-2.6563938174377306e-05,0.00011515852218603523,-1.632271664148808e-05,0.00017810242132255803,-1.626165246728321e-05,2.5116523970298368e-05,1.9181551643098854e-06,-1.4530329825477312e-07],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,2e-14,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,2e-14]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.20445827505314798,0.0072543677491656395,0.0002338543166228253,-0.002446872502086978,-0.0004282371709985438,0.000947398346475101,-0.0014584386224015308,6.711212588331474e-05,-0.0003530272990034131,0.0012460958229703022],[-2.8407385385022794e-05,3.3480990488298325e-05,-8.033385528197792e-05,0.00014974622201846175,-0.00025529204572615085,0.00017568586441698444,0.00019602452277013387,0.0006619735056117993,0.0016615886947644331,0.02253934096817916,-0.04081202041386566,-0.2707970789569842,-0.009329577244416505,-0.00011254258429529428,0.0002632022580511794,0.00017568586441698444,-0.00025529204572615085,0.00014974622201846175,-8.033385528197792e-05,3.3480990488298325e-05,-2.8407385385022794e-05],[8.919810469568069e-06,1.5904290630905676e-05,-0.00018234785097140827,0.000172805169001183,9.137421771387148e-05,0.00010483734262492656,-0.00019094200967610702,7.300773939484331e-05,-0.009383144869314955,0.003350799184419717,-0.013574656819146323,-0.007304427630797851,-0.01576096128557876,-0.0005680386375323264,8.613465231501988e-05,0.00010483734262492656,9.137421771387148e-05,0.000172805169001183,-0.00018234785097140827,1.5904290630905676e-05,8.919810469568069e-06],[5.9620840222799636e-05,-0.00010132388377818003,0.00017687189398349405,-0.00027196728509598883,0.00022216672195129048,-9.484229825539983e-05,0.0009389970397462081,-0.003563919368215035,-0.0008840205373189859,-0.0016487457304373856,0.00021203358253370447,-0.004223943440622402,0.0003111449026942109,-0.003494035346795284,-0.000956142600927777,-9.484229825539983e-05,0.00022216672195129048,-0.00027196728509598883,0.00017687189398349405,-0.00010132388377818003,5.9620840222799636e-05],[2.7397551509845858e-05,-2.69104552090169e-05,1.6308174272843634e-05,-4.358163367298899e-05,-0.00027140689512198204,0.00011407749196792272,0.00020689133945527748,0.0005740112387126485,-0.0016293925457462428,0.0004506286688271109,-0.0011066080824681714,0.0012566141427841602,-0.0018039133112145163,3.6450371701170885e-05,-0.0016184639561776213,0.00011407749196792272,-0.00027140689512198204,-4.358163367298899e-05,1.6308174272843634e-05,-2.69104552090169e-05,2.7397551509845858e-05],[2.070886674875181e-05,-1.7974873753136153e-05,3.0232612691389222e-05,-1.4320443588119551e-05,0.0001775254557262781,4.9007681807538996e-05,-6.497546623882928e-05,0.00017761339058505545,0.0011324170451954578,-4.209967766318168e-05,0.0006158806873736253,-4.209967766318168e-05,0.0011324170451954578,0.00017761339058505545,-6.497546623882928e-05,4.9007681807538996e-05,0.0001775254557262781,-1.4320443588119551e-05,3.0232612691389222e-05,-1.7974873753136153e-05,2.070886674875181e-05],[-1.170931218061122e-05,3.0159600722513742e-05,-1.0389007833953692e-05,5.8284843160522914e-05,0.00024434954976782544,4.464966014712764e-05,0.00019217193617228435,0.0001348374413640715,0.0011293408214215913,0.00017796494626445486,0.0005225817436947154,0.00017796494626445486,0.0011293408214215913,0.0001348374413640715,0.00019217193617228435,4.464966014712764e-05,0.00024434954976782544,5.8284843160522914e-05,-1.0389007833953692e-05,3.0159600722513742e-05,-1.170931218061122e-05],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
