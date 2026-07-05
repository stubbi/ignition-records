# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-05243e91620f on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-05243e91620f")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-05243e91620f","handle":"hf:davidkh","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.9771342881670401,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0000068124569295,0.31956416601143195,-0.005323808615853097,0.002715410302880474,0.00017214650821569907,-0.00011192010041772286,-0.0008240364946772636,-4.766964781103612e-05,-8.005778463161083e-05],[-0.00013822999847435297,-0.000366651926520001,-0.00033816027790940523,-0.00023356660583802088,-0.0006211156190557675,-0.000772504521645038,0.0006519662740830808,-0.057827396833115476,0.23865401391698998,0.0701950468805473,-0.037141983232150615,-0.0011207925630706292,0.003996095412981638,0.0013065464384983234,-0.0006283827987805276,-0.0007477364890928907,0.0008381166198123172],[8.220541093644621e-05,0.00030162619555087295,-0.0008065633268314163,-0.0010278491001413977,0.0007729394935317119,-0.0013222857921144095,0.012668703084326945,-0.007169548951761372,0.015364729951023505,0.02614908042632801,0.008645967531223767,0.0066589695199307,-0.0012349802071600384,-0.0005614525160510037,0.00047908056349591985,0.0005736184765185927,-0.00015696551051731035],[-0.0007251131885493538,0.000435445622580003,-0.0004813690200034569,0.0005554367561435836,-0.0004848595886008978,0.0007774249327447288,-0.004027049787035682,0.0036878754636850107,-0.0007728633479415236,0.0019079574140265633,-0.003535026371308535,0.0008779046242839319,-0.0010014616995830368,0.0017048495498509153,-0.0005371249494344975,0.00024113951455966915,-0.00013234222953841725],[-0.0007166608070987031,-0.00014429521568064908,0.00046560060209165685,-0.00032789349599708986,9.575070871571941e-05,0.00048155482384185485,0.0005949295149319583,0.0016853587750323372,-0.0012256315172085362,-0.001838925458701147,-0.0009012887067792392,0.0010316774446668395,-0.0009444426811386829,-0.000354919296859768,-0.0006069037319676148,-0.0006054014203392557,0.0003897616358670024],[0.00036725910810864876,-0.0005705394767290119,0.00043836727130833745,6.427758091357379e-05,0.0001236605241330285,-0.0001796473465549222,0.0003695421636008301,-0.0011235813089035935,0.0018521884598838479,0.0003275806450873971,-0.000155670776522059,0.0009621415379110603,0.0002002561383991082,-0.0003983290197547469,-0.00038505100158430086,0.0001515616938577556,0.00028219972905163196],[7.28233045766975e-05,5.164188789333555e-05,0.0004917164654679929,0.00012338414494383787,-0.0005295586089605266,-0.0006952561298887135,0.0009350136937535707,5.657925493474989e-05,1.9660830346582845e-05,0.00031252671808036224,-0.0002473233185096425,0.00039050920598706766,0.00048806033510464733,-0.00013011466131866419,-0.0001273985799080534,0.0001627789061493735,-5.032020806881273e-06],[-0.00014448364530627344,0.0004942331184476659,-0.0003246199600323747,-0.0010894521621916797,0.0004624744239441839,0.0003865214509969377,-0.0005410969050885587,-0.00010345050916050452,0.00033048237572244545,-0.00025017029568759244,-0.00037253950477312425,0.00026517414977392337,0.00010057210268637641,6.771940001406273e-05,-0.00028083225200478787,-0.00021469852692701443,-0.0005914404371968086],[-0.0002899868834452061,-0.0002509664598339724,-0.0001578699454047477,-8.386840871038573e-05,-0.0006335119645131028,0.0005823445886960857,-0.00024178830689992423,4.359095181703829e-05,0.00022823779024318624,-0.0005027027249564042,-0.0003959575356207267,-0.00015519671555159998,5.3644095654216186e-05,-0.00012805845179554787,0.00025427020323840957,-6.838923797712779e-05,-4.251579826977963e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.37056065797658616,-0.012046531612683051,0.0007874922177185843,0.0006521762403610281,0.0031055349749568775,-0.00017569773816601182,-0.0007268253478366421,-0.001071404841820196],[-8.728399990430836e-05,-0.00026357119258906957,0.0005546091785187183,0.0001320987492076576,-0.0019074190488363476,0.0011878848638628334,-0.01253578641006691,-0.05766840212861884,0.2519307374748898,0.01326375951292774,0.039448068645736085,-1.7359526130682093e-05,-0.0015551846777051251,0.0012259829977580828,-0.0007988617363334798,-0.0002369289459549415,-0.0003589070259573821],[4.4742772662294985e-05,-0.0008386125713858366,-0.00023637389414103864,-0.0007601398363638941,0.0024629180233479517,0.0006066061406433648,0.019166233366721897,-0.010016917887327045,0.02265785741453062,0.01793689819928649,0.02968967637405215,-0.003041335182208743,0.0006682849959307622,0.0011716760267875177,0.0018280437365429895,-0.0004608233416469676,0.00030861549919610816],[-0.00040714532031853475,9.813543252920031e-06,-0.0006780416402804769,0.0006051973133686018,4.642348355990173e-05,-0.0005692276126126135,0.0022167152986711258,0.002316779051026147,0.003852389672840205,-0.0009523418384988539,0.001889690452118219,-0.004537217427661798,0.000683805981218906,0.0005657546230444019,-0.00019846323407707677,-0.00039055112537642864,-1.1865292479295319e-05],[3.699496883783301e-05,5.692148197807885e-05,3.596625163521415e-05,-0.00011759563224285658,-0.00011096727471385969,0.0007960285852018465,0.0007330497780653666,0.0005077297563428992,0.0010639539150818457,0.00022090819197841062,-0.000930035421558257,0.0008727178954535187,0.00072539682005828,-0.00015427303447661123,-0.0001786487858837966,-0.0008692615402258085,0.0002379512861625128],[-0.0004520783842665146,-0.00011222768405277441,-0.0002999311622204299,-3.1885703311467445e-05,0.0005750355803579468,-0.0001903747964427388,0.0006773155099381843,-0.00036451071691891396,-5.771467046808608e-05,0.001444154777325947,-0.0005233800219165572,0.0007133645923924536,-0.0002512421975972502,-0.00011363512309483256,0.00018771203017373055,-0.00013462689951565865,0.0003568965010615338],[0.00012775140478527136,-0.0003185598536797673,-0.00010170920375119849,0.00014595442271981142,0.00017210006997083895,-0.00023660067115148937,0.0003976145430326656,-0.0005783818720304916,-0.0007474652084282814,0.0014192506663463522,-0.0006862278917394714,0.0005756237405521976,-1.0124681199658208e-05,0.00037568478809084035,-0.00015801591352532744,-2.431567318095607e-05,9.700616769104795e-05],[-0.0004967777557904658,0.001253509572799758,-0.00017320714946135606,-0.00040695018604922247,0.00011838424472075752,-0.0002547300447715398,-0.0007412869657797435,0.0004792247648918872,-0.0010908083572985776,-0.000572949395443648,-4.097852585015388e-05,0.0005703175737685006,-0.00032336034797227173,0.00030183062850613435,-4.4051288460363955e-05,-3.317544544829103e-05,-0.00047133522368461247],[3.906322537395239e-05,-0.0005310529664099944,0.0003633982161833879,-0.00016973712411135866,0.0002747964142470119,6.930545115181689e-05,0.00018499889651397113,-0.000319080188936024,0.0008998511336812193,0.0003472176687986124,-2.6709636234636032e-05,-0.00017537779686787247,6.410630346243592e-05,-0.00013698294699818425,3.155340795105398e-05,-2.29768203198409e-05,-0.00010018906600563558]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
