# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-8ef0980efb88 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-8ef0980efb88")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-8ef0980efb88","handle":"hf:student_qis3_2026","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.0,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.9999982868893567,-0.06058780362817586,-0.0007730970454875624,0.0021929061308366524,-7.182800925204914e-05,0.0006273814150243728,0.0003151690598699498,0.00016395719047091864,-5.866912591122935e-06,-7.217418799738212e-07,0.0],[0.0,-6.588564060600799e-08,-1.4924224135257233e-06,-1.6639162047433954e-05,-0.0011123740607340694,0.00012158290625049628,-0.0030356479572625364,0.0016816071356565887,0.002928673783375594,0.011374705827721938,0.13377837610873008,0.06735386880251966,-0.014200142739069306,7.532849901118447e-05,0.0025982799642164825,0.0002348853733255055,-0.0001409064072938711,-7.54713763502604e-05,-2.886464681176143e-07,2.444725179812998e-07,0.0],[0.0,-1.818863160393472e-07,1.8310736004800323e-06,-5.448044057565395e-05,-0.000525767531015867,0.0009917733396194606,0.00012629886813012497,3.108246152299924e-05,-0.00403761929842346,-0.011027668044152932,-0.008587094709020885,-0.00703296794361055,0.010951716925856406,-0.00346811080887911,-0.0008095276338810656,-0.0016231278370008504,-7.670261116041494e-05,-0.00012583762894437665,1.397513975462567e-06,-1.435033544729514e-06,0.0],[0.0,-3.2569471786630465e-07,-6.085249293310111e-07,-2.2452853909325432e-05,-0.00011751473863658848,0.0010058690902294645,-1.8774529847898743e-06,0.0025778415230816036,0.0008476653245230837,-0.0017134756701792408,0.0028056262345106313,0.0010882891713442052,-0.001686010692042955,0.001623010582327411,0.001180193764240189,0.0006169681135336652,0.0004286552115089604,0.00015177432178492417,6.452370179759227e-07,6.949225864444304e-07,0.0],[0.0,1.4232311050297273e-08,1.4365481284996938e-07,0.00010077367570303242,0.00014605978191633613,7.1237728306201766e-06,-0.0009971124074904115,-0.0004612985260296501,-0.0007989286772418006,-0.001137965211324265,-0.0009682808173417808,0.001894567383395946,0.0015091896919303199,0.001277365453096252,-0.0002722701773949123,9.932368741354773e-05,-0.00033378960314445075,-5.9106162659153216e-05,-4.3237078243234116e-07,9.065060454650708e-07,0.0],[0.0,-5.6948134917669524e-08,-1.939917347211031e-07,2.784566169257904e-05,1.5610880181895438e-05,0.00019672058340508734,8.225328419967363e-05,5.880274385488788e-05,2.6782345845728834e-05,0.0002683568357275126,-0.00024359315000099617,-0.00019925222011782238,-3.510212058350986e-05,-5.7331120061155825e-05,-0.0002716996445850591,0.00017658714721310317,-2.2529495402534005e-05,8.783535525488926e-05,4.2799819801983565e-07,-9.387582160202631e-07,0.0],[0.0,3.5259378698072264e-08,1.0851806481357298e-08,-5.150765613358159e-05,-1.2786701406454521e-05,0.00011345441740955333,6.90871588010356e-05,0.00011564449607309903,-7.96253701090372e-05,-7.886988333016656e-05,-0.00015486663205183695,-0.00039284003454420055,-0.00019902276559582153,-0.00014605416451736626,0.00036653203069343486,2.5417005510893575e-06,-1.2598824346007742e-06,2.854849720492772e-05,7.122989997216539e-08,6.218272812545148e-07,0.0],[0.0,3.348106288061856e-08,9.918333903472496e-08,2.39997293108755e-05,2.5923373559356244e-05,2.0728850047825998e-05,-5.0824118197300546e-05,-4.27209427168725e-05,2.6683735916814894e-06,4.526800381321295e-05,-4.071045979206912e-05,-9.984235528338825e-05,-4.352811933414721e-05,-6.179831429853312e-05,6.630659559972432e-05,-9.894564545077992e-05,4.278295413248085e-05,-1.1382239066534932e-05,1.44155252824141e-07,1.3015398758259021e-08,0.0],[0.0,-2.4336904352467533e-08,6.815066398099012e-08,1.2729845470359029e-07,3.931743802733514e-07,-1.3281240053577466e-07,6.160088641960109e-07,-1.8529216191158267e-07,-2.7338683373635765e-07,-1.8937411819081192e-07,-3.852822208691574e-06,-4.6079170841002995e-07,-8.569057239769551e-07,9.17153800896194e-07,1.2262371435058426e-07,6.61909094367683e-07,2.2935380137717937e-07,4.2911809026774926e-07,1.288478320825611e-07,-4.02512843776968e-08,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.2038532563869751,0.007055845603291091,0.005314194162206226,0.0017409240793935196,0.00016848836207728328,0.0003597299652381913,7.746740030779903e-05,-6.052633898259772e-07,7.339520678438619e-07,0.0],[0.0,6.079767702272534e-07,6.462769427530636e-07,-5.164089778156006e-06,-0.0006167281894246876,0.0023905552098618106,-0.003311447247945311,0.008111875961811963,0.0018887629018791902,0.01284702393949929,0.11189257911290695,-0.07939850209396931,0.009120124177992,-0.0028912950688055375,0.0015902351964951487,-0.0014665409492611583,0.0005540637549263667,-8.701203462419353e-05,-3.0450194282496537e-07,-1.7798129659914284e-06,0.0],[0.0,-4.4407198564866496e-07,-2.0806014489420304e-06,-0.00010116672404155127,-0.00021270621640397222,0.0009673337644401892,-0.0016684826700387907,-0.0009289756747905629,-0.0023586386271273662,-0.008105352195226274,0.013538288840376821,-0.002576948006216996,-0.0014158050562467514,-0.0011276308522640826,0.0010130025940101024,-0.0005646254307957216,0.0002450309162222183,1.8235809125589843e-05,1.1929295567269852e-06,2.0994569497040296e-06,0.0],[0.0,9.685834426328253e-07,1.8599236451113316e-06,4.8801129004531744e-05,9.36008152839102e-05,0.0009827922354506708,-0.0005413548802897288,0.001923332184931255,-0.001984130274854786,-0.0010523453499573202,0.0026476208511062417,0.0012447749830519605,0.00018363491509826868,-2.2903047344130902e-05,-0.00023410061626570342,0.00042706242530426037,-8.087207337481789e-06,1.7566859150984806e-05,-5.944492794734428e-07,-1.8452435608239858e-06,0.0],[0.0,-3.856963794038686e-07,6.552867094055337e-07,-3.993389945690944e-05,-5.885455576456216e-05,-4.337983271535841e-05,-0.0007548850779749146,0.00029637250905546433,-0.0007736386932346615,-0.0012578571477052914,-0.0010507914261566153,0.0002537251698541729,-0.0009604987811915309,0.0009670290777852756,-0.0004565813944840828,-8.322154338406747e-05,-0.00010023372521718421,6.567621729270197e-05,-3.3657095476439093e-07,1.2955397304452628e-06,0.0],[0.0,-1.625714189999147e-08,-1.8125328373756345e-07,-1.1162368400285784e-05,0.00010741654779937586,0.0001004354151561723,-4.63423587176079e-05,-8.086301136512653e-05,0.0003128311186122504,0.0002614242761775906,-0.0011097632512994324,0.0004761930972248771,-0.0002387589882882851,0.0001813388269422469,-0.0002484567791844832,9.31589931685848e-05,6.948408620941233e-05,1.0723338468817456e-05,3.515906212411284e-07,-7.39729594528559e-07,0.0],[0.0,1.108686942605418e-07,-1.529250403471568e-07,-3.593511083477989e-05,1.584544160618723e-05,3.4099015287772696e-05,2.1793510422478704e-05,-0.00012738679369208298,-0.00021399316125898248,0.00019722784025992047,-0.0003471148261804145,-0.0002226916202382744,0.00024508038581405996,5.3375275750748065e-05,-0.00017686995915535168,8.445940341946339e-05,-2.097237723104222e-05,2.4254263420217112e-05,1.8105359290846155e-07,2.90182294313653e-07,0.0],[0.0,9.942826178172543e-08,3.8679983866508965e-08,1.7014337694782792e-05,-2.8812431464471618e-05,1.0462254972221605e-05,-1.3693628284174924e-05,-4.070073891876774e-05,1.403168895908272e-07,7.260248112612374e-05,6.644025361864043e-05,-1.7179381294637322e-05,1.6512025223882736e-05,-8.457942772672106e-05,4.14586687833503e-05,5.953256878143885e-05,1.9572712453472765e-05,3.137371781284656e-05,2.4171898349298285e-07,1.602394059447386e-07,0.0],[0.0,-1.7291953174431207e-08,3.036681709742375e-08,1.6345735503240208e-07,2.977424891904322e-07,1.1710576683872706e-07,-7.734917105589051e-07,-1.781672012226623e-07,-1.347473330909453e-07,1.2228978480864331e-06,1.8587192252351159e-06,4.467628079744499e-07,1.153280538746041e-06,1.3999647966751334e-07,8.384353609238851e-08,5.426149798257638e-07,4.400151651698225e-07,5.382947902165134e-07,1.5139851506074905e-07,-1.9083013238356357e-07,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
