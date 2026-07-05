# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-2402305b3d06 on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-2402305b3d06")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-2402305b3d06","handle":"hf:davidkh","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.9765207334704135,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0000068124569295,0.3211977975831253,-0.005958365591454579,0.0011027123485100269,0.00026544804788176257,9.799517722729485e-05,4.0155252375819507e-05,-0.00010824598289876122,-9.622901174096792e-05],[-0.00013822999847435297,-0.0002692126763357188,-0.00024174196450376731,-0.000604553468758266,0.00021058900981850862,-0.0010734938181519594,-0.001824133264496266,-0.05926206972759314,0.23844737454536682,0.06913754704927137,-0.03721427084476702,-0.0018933898340821507,0.005277736642143539,0.0010375822258437888,-0.0007127356464336281,-0.0005043929899089001,0.0008381166198123172],[8.220541093644621e-05,0.00030162619555087295,-0.000563507565767275,-0.0011017157210611414,0.0006607119269873237,-0.0015945848532368913,0.010984068637075198,-0.007010721143288878,0.014871917525497009,0.025456428195716547,0.008023370955977953,0.007724856614564566,-0.0018747151748934633,-0.00031353596872689025,0.0004601749750259774,0.0005736184765185927,-0.00015696551051731035],[-0.0007251131885493538,0.000435445622580003,-0.0004813690200034569,0.00047160630119223935,-0.0003401289107227631,0.000548929128025292,-0.003284832855979461,0.0038507052768688385,-0.0019396890357983054,0.0025395434192076673,-0.004902535635817756,0.00045996598681201877,-0.000884633348232388,0.0015056086745896115,-0.0005371249494344975,0.00024113951455966915,-0.00013234222953841725],[-0.0007166608070987031,-0.00014429521568064908,0.00046560060209165685,-0.00032789349599708986,-8.561470791369537e-05,0.00019953032549352564,0.0005734688487720946,0.0009984388982798432,-0.0006618645745283498,-0.0014215257121762345,-0.0003511580879433312,0.0006304212168985525,-0.0008112422989740204,-0.000354919296859768,-0.0006069037319676148,-0.0006054014203392557,0.0003897616358670024],[0.00036725910810864876,-0.0005705394767290119,0.00043836727130833745,6.427758091357379e-05,0.0001236605241330285,-0.00038139738432849075,0.0003771370830519969,-0.0003210587108009984,0.0012440460775055228,0.00015891172383021113,3.1724290376241833e-06,0.001073695653012612,0.0002002561383991082,-0.0003983290197547469,-0.00038505100158430086,0.0001515616938577556,0.00028219972905163196],[7.28233045766975e-05,5.164188789333555e-05,0.0004917164654679929,0.00012338414494383787,-0.0005295586089605266,-0.0006952561298887135,0.0008240723424045278,-0.00032165452976967354,-0.0002491250870498911,0.0005844199452333184,-0.00013252206681240442,0.00039050920598706766,0.00048806033510464733,-0.00013011466131866419,-0.0001273985799080534,0.0001627789061493735,-5.032020806881273e-06],[-0.00014448364530627344,0.0004942331184476659,-0.0003246199600323747,-0.0010894521621916797,0.0004624744239441839,0.0003865214509969377,-0.0005410969050885587,-0.0002967214185015775,0.0006036509995002899,-0.0003164639642391048,-0.00037253950477312425,0.00026517414977392337,0.00010057210268637641,6.771940001406273e-05,-0.00028083225200478787,-0.00021469852692701443,-0.0005914404371968086],[-0.0002899868834452061,-0.0002509664598339724,-0.0001578699454047477,-8.386840871038573e-05,-0.0006335119645131028,0.0005823445886960857,-0.00024178830689992423,4.359095181703829e-05,3.853117747871135e-05,-0.0005027027249564042,-0.0003959575356207267,-0.00015519671555159998,5.3644095654216186e-05,-0.00012805845179554787,0.00025427020323840957,-6.838923797712779e-05,-4.251579826977963e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.3637698577079827,-0.0119357316455013,-0.0004810550293702251,2.6822131689389138e-05,0.002420903824510018,-0.0003527735503308958,-0.0007333453780516235,-0.0007701002108644975],[-8.728399990430836e-05,0.000146070887653532,0.0001875311638429127,-0.0001353042646057445,-0.0012695344521740967,0.0018945076422804152,-0.012315164901888213,-0.05783968819115747,0.24612106153819066,0.009480650388097565,0.037392971557361786,0.0005664661804760045,-0.0005156000536465833,0.0007509374612838336,-2.5456501429192853e-05,-0.00036946547281266047,-0.0003589070259573821],[4.4742772662294985e-05,-0.0008386125713858366,0.00021256385051316167,-0.0005645495001606238,0.0012023111651830697,0.0005962036339511279,0.020747331400105855,-0.0107036559046744,0.02457172102110712,0.018611381289928976,0.03139508314352376,-0.0028004939623575485,0.0006281761232580999,0.001188712944533379,0.0012893744587041773,-0.0004608233416469676,0.00030861549919610816],[-0.00040714532031853475,9.813543252920031e-06,-0.0006780416402804769,0.0006702923058482814,0.00011764624203774597,-0.0010766531715421992,0.0024352040098520695,0.0028187468944425916,0.003204661854122388,-0.0014778591261886396,0.0023649520293082694,-0.003787275025588263,0.0007734963074291093,-0.00012835678696131823,-0.00019846323407707677,-0.00039055112537642864,-1.1865292479295319e-05],[3.699496883783301e-05,5.692148197807885e-05,3.596625163521415e-05,-0.00011759563224285658,-6.229115306780817e-05,0.00026528614645571246,0.0003723443904007553,-2.1377560251957127e-05,0.0002438018011258031,0.00029792417308005097,9.470726610433282e-06,0.0008936899336641918,0.0005998806674356193,-0.00015427303447661123,-0.0001786487858837966,-0.0008692615402258085,0.0002379512861625128],[-0.0004520783842665146,-0.00011222768405277441,-0.0002999311622204299,-3.1885703311467445e-05,0.0005750355803579468,-0.0002774857904735927,0.000543690292539136,-0.0004994054747542022,0.0002899874491679679,0.001036294775050886,9.448509043318301e-05,0.00045179785347328893,-0.0002512421975972502,-0.00011363512309483256,0.00018771203017373055,-0.00013462689951565865,0.0003568965010615338],[0.00012775140478527136,-0.0003185598536797673,-0.00010170920375119849,0.00014595442271981142,0.00017210006997083895,-0.00023660067115148937,0.00032984992593522845,-0.0005710784143230035,-0.0011142498161456384,0.0008411001330176726,-0.0005010981014386094,0.0005756237405521976,-1.0124681199658208e-05,0.00037568478809084035,-0.00015801591352532744,-2.431567318095607e-05,9.700616769104795e-05],[-0.0004967777557904658,0.001253509572799758,-0.00017320714946135606,-0.00040695018604922247,0.00011838424472075752,-0.0002547300447715398,-0.0007412869657797435,0.0006390744436135581,-0.0004717472777985929,-0.0006781028480078578,-4.097852585015388e-05,0.0005703175737685006,-0.00032336034797227173,0.00030183062850613435,-4.4051288460363955e-05,-3.317544544829103e-05,-0.00047133522368461247],[3.906322537395239e-05,-0.0005310529664099944,0.0003633982161833879,-0.00016973712411135866,0.0002747964142470119,6.930545115181689e-05,0.00018499889651397113,-0.000319080188936024,0.00046045861403169036,0.0003472176687986124,-2.6709636234636032e-05,-0.00017537779686787247,6.410630346243592e-05,-0.00013698294699818425,3.155340795105398e-05,-2.29768203198409e-05,-0.00010018906600563558]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
