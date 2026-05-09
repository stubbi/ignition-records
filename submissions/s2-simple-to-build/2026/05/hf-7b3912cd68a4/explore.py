# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-7b3912cd68a4 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-7b3912cd68a4")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-7b3912cd68a4","handle":"hf:phanerozoic","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.6143849721877295,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.005369278459708,0.044092810279154675,-0.017216917369785666,0.0002807805490554588,-0.0017017895597126213,0.00011217910767476945,-0.00018922501847751417,-7.3578310056718824e-06],[-5.396473036692428e-06,4.479375452304101e-05,-0.00042163603403027174,0.0012573962593959843,0.006260488656621137,0.006555015643836873,-0.07928477541156921,0.10824199131829552,0.001634144971210132,-0.00013164923274170122,-0.0020315132750653862,-0.0012940356729925688,-0.00039706192256640384,-1.4626629223693281e-05,-1.958857160702109e-05],[5.66298443391661e-06,-0.00011549483902581012,0.0002000211784526121,-0.00034616970844495766,-0.00031014338450688974,-0.0019794253325263796,0.012552995883045336,-0.0014904114977148297,-0.0017622294627908444,-0.002161356444385752,-0.0026758891671034672,-0.00022689686676530314,-9.901642532377989e-05,5.770134459893181e-05,-5.648766824657752e-07],[-2.2699554963709374e-05,0.00012770721981486847,2.884159042522169e-05,0.000979640060934265,-0.0020796158733256617,-0.0007965644257555812,0.004018262303498433,-0.005875977422505118,0.0018567436951605516,-0.0001761161509576157,0.0003070516205615774,-7.70115179902129e-06,1.0424406197149337e-05,1.9240056049926716e-05,-3.734837232146449e-05],[1.0450663285433788e-05,-0.000136451301528998,0.00013364933417134888,9.219978100288948e-05,-0.0006278166569522334,0.001042358897569705,-0.0014304398105903686,0.0002688503653393664,0.00116389598201965,-0.0006049836310150107,0.00029808599079576863,-0.00021344170975553273,3.723978418144341e-05,1.0180330584652545e-06,-1.2360571345443758e-06],[3.789942659081142e-05,8.391453066219414e-05,-0.00026577703830099646,-0.0002578075434355182,0.0004899163438229295,-0.0001472057956912197,-0.0004627691031518034,0.00012605673994593183,-0.00016484174882147487,3.286238329684503e-05,0.00011470403204305779,-0.00011880970672663282,3.386699959845203e-05,-2.006587064555743e-06,3.532170322850834e-06],[2.886410932152945e-07,-3.4355168618110806e-05,5.0208485821179345e-05,-3.3411195654744375e-05,-9.705554748061382e-05,1.3991101668092726e-05,-5.286567360360408e-05,8.528249191428769e-05,-6.426488617654541e-05,3.996897773298512e-05,-9.310989984088744e-05,1.5377884295098723e-05,-2.7303412128706924e-05,-2.86300976616569e-05,-2.2903012221041617e-05],[-8.372134054418344e-07,-3.54617897990762e-05,2.4390142260456787e-05,3.8636255366314047e-05,1.644853006945991e-07,4.4229883897010725e-05,-1.746561793892191e-05,-3.5964549193818857e-05,4.988574443657669e-06,3.899764477547428e-06,1.7730133341682054e-05,1.3829561579688818e-05,5.027021794105504e-06,3.885591853901403e-06,3.5989589447677645e-06]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.16105960118143897,0.014322194866193287,-0.0011287117030654382,0.002431834991842488,-0.00018742364854314365,0.00025052489415470635,-1.9125020522888016e-05],[2.4809723554708396e-05,0.0001515106958456222,-3.383416348938701e-05,-0.0002616651913677599,0.0008089797673940392,0.013202985811613738,-0.06733357513183473,-0.14145067071322784,-0.0018992818942200728,-0.006988525695184967,0.003022170020309843,0.0006204305652262982,0.0001678894417435491,-1.4052699045708182e-05,5.041321516084577e-06],[-2.2217590634579704e-05,-4.094456665035402e-05,-0.0001763210984730374,-0.000396130697029715,0.0001988572337241362,0.004302964356393284,-0.0018483601546052833,-0.01675644389315988,-0.0011044021343183618,-0.00022559947030489084,0.0013069770566873488,-8.630068511495362e-05,3.2008637751190924e-05,-3.808099461388134e-05,-8.329520540890575e-06],[9.73075142167546e-06,5.2937899990060184e-05,-8.2154767675784e-05,-9.46817848659382e-05,-0.0007727935471234191,-0.005438107086778725,0.00311037547301963,0.0012166137084056528,-0.0008849769700817908,-0.0011240634811744725,0.0003782171186094326,-0.00010109074582100411,-5.276613015563547e-06,-4.4464078212874314e-05,-4.4590477001499204e-05],[6.248114242762417e-05,-4.162597373848171e-06,3.139215894177474e-05,0.0007947889056716513,5.9843379630763846e-05,-0.0014489743549974626,0.00012655401661247265,0.0003674474057276796,0.0001063624808413608,5.180378585176565e-05,-1.169564783647808e-05,-1.3551500416323696e-05,-1.8376378987451303e-05,2.12338396529949e-05,1.4315569841280786e-05],[-2.4560594947317982e-08,6.23614964390991e-05,7.783809089837868e-05,-4.0838102149077545e-05,0.00025358618013138364,0.00048417950579978037,0.00021060526353787319,4.249922056821526e-05,-3.804860395514712e-05,-5.672137492770058e-05,-3.571075377473553e-05,0.00011235581709833309,-1.1944278528035659e-05,9.331225482204852e-06,1.3531178669098823e-05],[-5.603764904342932e-06,4.7740599306883796e-05,-3.446035275087359e-06,1.0560861183271894e-05,3.200548694908294e-05,-3.3513512110938056e-05,5.3291692657934266e-05,-3.20795920812931e-06,1.5189083474366806e-05,2.5356593395808072e-06,7.202614382545127e-06,5.0035341434988373e-05,5.00139923701247e-05,4.239484377882018e-05,1.7639415622630084e-05],[1.3876427947966376e-05,4.993976168072034e-06,-5.068473458566023e-06,2.7976459969835567e-05,5.2761690268646656e-05,-3.932532184998604e-05,3.3193927134892734e-06,2.9844697290385128e-05,1.7541379920971175e-05,2.21275490100799e-06,-4.795399617415316e-06,2.310879451106467e-05,2.1045901461885034e-05,3.944454702279472e-05,3.875030871659862e-06]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
