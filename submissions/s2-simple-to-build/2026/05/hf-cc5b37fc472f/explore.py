# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-cc5b37fc472f on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-cc5b37fc472f")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-cc5b37fc472f","handle":"hf:lhhhhappy","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.6257077281207355,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0000012894436232,0.05872516202760938,-0.004776624616511424,-0.0015868869559600702,-0.0019387945482138129,-0.00013494336805915626,0.00012055715567432485,-0.0001274593023195496],[-0.0004286323109938169,-0.00018009379962919276,-0.0007285748309127206,-0.0009521734637860535,-0.002280031090429822,-0.005522964441248626,0.005145322093538294,0.10984709110534938,-0.0700947567849062,0.005653461332600918,0.0023687721932194477,0.001391327302790225,0.000687723270411809,0.00048438126882391705,0.00044015366400152617],[-3.206071459167634e-05,-0.0006479433280686974,-8.771405557966058e-05,-0.0010212760149343706,-0.00043875711731158423,-0.0016626474949914113,-0.0011340264847572274,-0.003970938341482035,0.008080283896677145,0.0017619680991273598,0.0013078280694332467,-0.0009401086459465472,-0.0003877272799668623,-0.0003476328225239095,-0.00020697365262532544],[2.342794865372369e-05,-0.00020661142042056773,5.1157818172408063e-05,-0.0002278562512550445,-6.383423169107474e-05,0.00010134826916370778,-0.0025396128139252906,0.0016378675244086772,-0.008638433344275094,0.0002529988024458547,-0.0014681670797356454,0.0006432702574003607,-0.0003321926897297348,7.41436545933655e-05,-2.592190021770997e-05],[-4.184614988273144e-05,1.5846119103839168e-05,0.00017301866449984953,0.00028997611808476907,-0.0004539213109436797,0.0010136964135520116,0.000567313839757947,-0.0037129516737229766,0.002137169938612842,-0.0016109652330890997,-0.00031393400977695635,-0.0007893248078441209,-6.336257282305802e-05,-7.829726022415044e-05,0.00010771320826672664],[-4.723212848289435e-05,0.00011117810361998608,-0.00020241995272689826,4.7390857382765566e-05,-6.860038188572058e-05,0.00018900356996964478,0.00037451374813855174,0.0010551155943554305,0.0004690814648510088,-0.00011673968692816573,-7.719893931696917e-05,0.00010280575856367862,1.1468647149545194e-05,3.739921986553273e-05,-4.65520487680707e-05],[2.416520289553773e-05,-8.476319028189926e-05,1.967567349330728e-06,7.522396936480718e-05,-2.729596463056572e-05,-0.00013964590837440758,0.00024879270707818817,0.00016668665450736707,0.0003016440679531016,-0.00018005627034638942,0.00020347487819460713,5.788982914866775e-05,-1.1568501936132386e-05,7.350861624028756e-05,-7.64044021552129e-05],[2.6346327951077043e-05,7.425710837578382e-06,3.665800088695307e-05,-1.9075071307832804e-05,5.3339880069778824e-05,3.344157682543341e-05,-0.0001762910620311338,7.621501681811373e-05,-4.105706827585396e-05,-3.800011499115094e-05,-2.0817988449266746e-05,-7.109888328980316e-05,-0.00010954576200680749,-3.578953900630696e-05,-5.810320020395081e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.17935738458629927,-0.005641583789715313,0.003268241636825519,-0.0018113231066368223,0.00012172109499513343,-0.0006196361009274701,3.656507951930067e-05],[0.0002853321411504725,0.0001599193647790364,0.0003348475118566589,0.00018184742739257522,0.0018995851891376078,0.0006823826359155548,0.0031377801708639334,-0.12922476258452495,-0.05927578075158409,0.004161108812094092,-0.00027148057451885826,0.0008491644824332559,0.0001466225797635458,0.00022496730407940032,-8.858169491731282e-05],[-9.882594765003843e-05,0.00036588124504639195,0.0001461418003915861,-0.00010361861332244223,-9.45638012700541e-05,-0.0013070283897190064,-0.002388996187596597,-0.008296978179460473,0.0005720512656484504,0.004880661677629152,-0.0006780525885465544,-0.0009189850261829526,2.8311059783030255e-05,0.00011237226192433515,0.0001344815510897339],[-0.00011403139153321348,3.6727013581095154e-05,0.000144140436257976,-0.00032143899503971095,0.00021440575350164317,-0.0011870593952634043,0.0032460529481344313,-0.0016485499437347497,0.006392230190602277,0.0009930164876309983,0.0010038674119605961,-0.00016866141532693475,-5.2662294788498237e-05,0.00010023932443157331,7.54199480922494e-05],[-4.414924897425504e-05,5.8789203656313834e-05,-0.0002110682579260521,-0.0007679645764522182,-0.00019661059374659364,-0.000577704673755515,-0.00029818772427334366,0.0028408557617247377,0.0009081027244485171,-0.0002620067610621932,-0.00111081146015752,-0.00036375010569769444,0.00014032435972668805,0.00022286607263397355,0.00012204860958145577],[8.42684817629225e-06,-0.00014466442706473606,9.319254745347943e-06,-0.00012083940249430992,0.0002475602325181417,-0.000254488096929517,0.00023057322356045986,-8.865311894110496e-05,-0.0014394479012489738,-0.0015529715270532192,0.0003258958194453257,-0.00022512390675684393,0.00029560288488380654,1.5067856962618358e-05,4.00420084954197e-05],[-2.849592369719217e-05,6.423740568876218e-06,0.00014988226907248746,-1.0532251128868474e-05,5.477058159540136e-05,5.512994725982359e-05,-0.00020777031713027535,-9.149985457845871e-05,-0.0006810797419135586,0.0003135039552144419,0.00030469648510724476,0.00024051250183550324,0.00011596853073687899,4.8635302063063985e-05,2.0476337644688127e-05],[-2.0429236443645625e-05,-3.0616701952814105e-05,-1.8681366602253355e-05,-0.00010397830272291175,-8.473266007110556e-05,-0.00018088244609973698,-8.197000620823643e-05,9.966387329988527e-05,9.054856808086187e-05,0.0003136801418670335,0.00023626799767339723,-4.955094566975949e-05,9.218252712929982e-05,5.366951107395687e-05,0.00011429984626916141]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
