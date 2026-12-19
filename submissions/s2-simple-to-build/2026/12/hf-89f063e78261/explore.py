# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-89f063e78261 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-89f063e78261")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-89f063e78261","handle":"hf:L","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.6224450624656012,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.00919887032358467,-0.0081470276706171,-0.00159227463405018,-0.0003335407943120661,2.5387714114960287e-05,-3.1879592586370305e-05],[-4.879768806299741e-06,0.0002570908222576295,0.0006653310775364659,0.002526606215816223,0.004143027782591546,-0.061633315416743065,0.11541557874087774,-0.011953857517483662,-0.006171230801401537,-0.000990463527602777,-0.00016272951691440198,-0.00014652806111812552,-9.586368792274553e-05],[2.0609288443107973e-05,-0.000450115877122194,-0.0007632199492277339,0.0005588642254174703,0.005093591058591894,0.022726872369990454,-0.020770647038723916,0.004506755497795918,-0.0033449780928550676,0.00018082215688214402,0.000257272516168766,6.956923535443562e-05,-1.498458371115311e-05],[-3.606377887133203e-05,0.00018627074293631147,0.0007007096054987601,-0.0019424311401515855,-0.004234015915683293,-0.002699567984421523,0.003835669228770885,0.0024386681037522795,-0.0012474353194507268,0.0005683101145627317,-0.00013097627334691527,-9.834787630991234e-05,-6.236862133028208e-05],[3.281410086982772e-05,8.733531874375295e-05,-0.0002788966416625586,0.00010688953652750867,0.0006678348293300958,0.0009763890170110745,-0.000663914122630931,0.0004536351945737226,-0.0003377218875675371,-0.0003225740017802231,-5.751207217619393e-05,6.320163534182911e-05,2.2200855134704608e-05],[-5.227921657680563e-05,-0.00015917682228177793,-0.00023557888889346528,-0.00014353604730500536,-0.0003931225279845544,0.0001442668306905978,1.4419744027321819e-05,0.00020644316252270336,-0.0001409271603609543,7.267555109271914e-05,5.762650830042737e-05,-5.390873936106638e-06,-1.6070519594450216e-05],[-4.859058075071759e-05,7.499996054516195e-06,-4.0073518419243624e-05,-2.638860538767327e-06,3.3640117578293655e-05,5.001945907588858e-06,0.00015220712856274502,-0.00011648943569886024,-9.133591549379974e-05,5.358733666357718e-05,-3.682684220983952e-05,1.202893559154957e-05,3.082517616768633e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.09514607264902764,0.008770420716236928,-0.0014149707856365185,-0.0006070260216490026,-0.0003093857740553814,-0.00010847252276908403],[-7.734391002646352e-05,-0.00014128048730322536,-0.00023499585708875733,0.00035637003581983197,-0.0026989950865095383,-0.07656702322491502,-0.12952626305577533,0.016321650692232133,0.0029771895804978563,-1.0054721612603436e-05,-0.00010717903455990894,0.0002894556410489112,3.502415193298992e-05],[0.00013331624029814436,-0.0001665013288145438,0.00023133332192130007,2.3135185310693207e-05,0.004586620126776001,0.006160809233238047,-0.012741663770605092,0.00011183078107711234,0.0012751979663281892,-0.000750596274747147,-0.00040731263800424975,7.25470250395549e-05,-4.6502941998480314e-05],[-0.00010246931124714685,-2.2484303641885033e-05,-0.00011301972661228486,0.0005609627122370764,-0.004200406029977633,0.004270352021270402,-0.006180958558093827,0.000600507990557706,-0.00010835037498560502,-0.0009287053933369699,1.270699741936662e-05,3.426971359852219e-05,3.3679343916012294e-05],[-7.346504668223642e-05,-0.00013909643410199446,0.00012266420618971705,-0.00017672377730493908,0.0008220741859651553,-0.0005761414966273832,-0.00010097377770301097,2.770092105123612e-05,0.00021824284126720193,-1.3171356012521365e-05,3.387033722490671e-05,-0.00016199424892127142,-1.6358271029971163e-05],[-8.419282255033065e-05,5.972878762257188e-05,-1.94526947963081e-07,0.00012150837072918512,-8.827198108697554e-05,7.647948050330176e-05,3.55319698479941e-05,-0.0001472944817793409,-2.1571778959673305e-05,3.4677494124156705e-05,8.949806411937229e-05,-3.8527466423001275e-05,-8.820408130118365e-06],[-4.961502838287937e-06,5.389252355202532e-05,1.8625742479636186e-05,8.391684906526313e-06,-3.943258896996906e-05,-3.2050488742962307e-05,-1.6615646680932923e-05,-4.6016519878240075e-05,-9.62547658603949e-05,1.8301325452053287e-05,2.1845854677396454e-05,-5.905444754787545e-06,-2.6347183839645818e-05]],"n_field_periods":4,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
