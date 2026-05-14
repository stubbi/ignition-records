# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-c1ce930e86ef on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-c1ce930e86ef")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-c1ce930e86ef","handle":"hf:triaxis-atum","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.972134562783863,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.31912433370097587,-0.004990139941344726,0.0017490409719972653,0.00030828343380717434,1.5481249761649933e-05,0.0003465301102953963,-6.617527689182698e-06,7.505042811387997e-07],[2.290615068111486e-05,9.81428203585011e-06,8.319873554829856e-06,2.751200599338538e-05,0.0001805821652770359,-0.0019028038593061213,-0.001999799362438928,-0.05872557192970215,0.23751900170513415,0.07055241428127047,-0.03526277181595022,-0.001224977703188722,0.0049467917989047755,9.159126206192917e-06,-0.0003706021340540612,-8.940676456444732e-06,-1.033652240336594e-05],[-2.210799783662492e-05,-9.037535789334876e-06,-1.0278885849958412e-05,-8.343558675754474e-07,9.612096500283192e-05,-0.0008665834262573237,0.008847399826659887,-0.006199712730699802,0.01311691621064902,0.024656239543659527,0.006151100435984414,0.006338143277390132,-0.00035122443315028395,1.484026838622451e-07,-3.615110206470264e-06,2.2960585477650906e-05,-8.396999693509852e-06],[1.967286337036721e-06,3.4643016556582697e-06,-1.1110231706437857e-05,1.96311204879287e-05,-0.00023184659329857728,0.001864192072880961,-0.002866591834059291,0.003237529920895405,-0.0031996386121335755,0.0029278462334356658,-0.005691643357887776,0.0009277305516098137,-0.0002669580568613162,0.0004699249320802766,-1.922400700587367e-05,2.5391289592663615e-06,7.705240180552531e-07],[-8.291060600638869e-06,-1.1950004550268424e-05,-1.3136615226722844e-05,-5.853120724388268e-06,-0.00014741500320531101,-6.967435232056222e-05,-4.1640976862286755e-05,-9.645810630602022e-05,-8.89263568219867e-05,-7.284563770157896e-05,-0.00014851453806269453,-0.0001636645386965158,-0.0007581043959944514,2.143178965174553e-05,3.2985973512827425e-07,1.4799221739806399e-05,7.629115844123641e-06],[-1.2103392242883077e-05,6.618704297001321e-06,2.791304023098884e-05,-6.99273596274361e-06,2.1025742640902718e-08,-1.961282579340832e-05,-9.59486700314537e-07,1.339981285572962e-05,-2.078877076514192e-06,-1.0939957210743655e-05,0.00028385966372693384,1.7845630779544316e-05,-2.660090495005385e-05,1.954905537346534e-05,-1.300959800353935e-05,-1.5515120364168153e-05,1.4971515757794086e-05],[1.6962999185771877e-05,7.972183640311307e-07,1.2520680762170626e-05,8.55061477481454e-06,3.6123870316522213e-06,7.0334055722147726e-06,1.2423087989161915e-05,-2.2586038015327154e-05,-1.3182295440519952e-05,3.1981887512429757e-05,1.3121152730952865e-05,1.748276150255343e-05,1.2310730739411716e-06,-7.004834241908909e-06,-3.868404844952667e-06,-2.772399330669711e-05,-2.3308266283921567e-05],[3.4491273486557323e-07,1.2307794547721365e-05,7.705817314328797e-06,-1.9107091321482586e-06,1.1111492024358818e-05,-1.990688784571179e-05,1.1114668120828112e-06,-2.2068096952390394e-06,1.6680234081215772e-05,5.12660676569396e-06,-1.8124471208050817e-05,-3.073962645999055e-05,-5.306234956352119e-06,6.297864636903433e-06,-3.4036391519550404e-06,7.374574905633185e-06,3.3180887515476995e-05],[1.2215896852014628e-05,1.0559935752574113e-05,2.5619681249331916e-06,1.7645800356476817e-05,1.9063627354842168e-05,1.3591210753357786e-06,-1.727726159620404e-05,-1.9293547657379668e-05,9.497003639405823e-06,2.1968038839237087e-05,-1.464211130208489e-05,-6.433859121651064e-06,-1.2744904771313453e-05,-3.1868035065735386e-06,-2.981684577579867e-09,1.0688699108382421e-05,-4.0347162019370305e-06]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.36351516504521697,-0.010378369824373351,0.0009101321034427717,0.00010120860004335422,-2.872645609504269e-06,1.378947106046427e-05,9.199138212186458e-06,2.7686383677942586e-06],[-1.0905492533528351e-05,2.711433069197798e-05,5.147962937900345e-06,-7.183553550920579e-06,-0.00020215466808739952,0.002576347430158169,-0.01277046011520451,-0.056332234576674946,0.247142170036912,0.012422013817946461,0.034750174731289475,0.0003486981056405596,-0.00027436753388452337,-2.3585448884778292e-06,-1.6861424609012125e-05,9.967415609769305e-06,6.784509914541965e-06],[2.797612156803174e-05,-8.153677400011858e-06,-2.0327880591250435e-05,-6.084254419288248e-06,0.0006240477378108555,0.00014776762859594877,0.021244775952516143,-0.009515917931302676,0.02355218559746271,0.01807924002346659,0.03166527492761367,-0.0023651858120281506,-0.00020983430769774418,1.3677254321494402e-05,-2.8148566660912484e-05,1.9798824226041116e-05,1.9902699850335083e-06],[-6.327514086786625e-06,1.0527754106866835e-05,1.0357061306603409e-05,-2.2393886498755945e-05,0.00041818419118892607,-0.0009336060204671245,0.0024625298350313897,0.0019049938763308393,0.002555834368796068,-0.000594199566958356,0.00403576913819242,-0.00214407723987825,0.0006531091981518782,-1.4622300591718883e-05,-1.8247936302074003e-06,1.303240994419397e-05,1.4553911445097926e-05],[-2.985666661390478e-07,6.69887126190019e-06,6.5221799660718855e-06,2.511246070592679e-06,0.0003445171132442252,0.000324723142494862,0.00013974939904383394,-1.2285982116971584e-05,0.0005509141522043219,3.745719648262464e-05,-0.00015343404029127426,0.0005609226926588623,0.0002225658732234508,-7.853434003154308e-06,1.3743458581407452e-05,-2.275533069133441e-05,-3.911907686632216e-05],[2.8397437648764365e-05,8.624493889281495e-06,-4.395483619521763e-07,3.255266548311054e-06,8.552546970985146e-06,-7.676287621950171e-06,1.1715415713768653e-05,-1.3365366731607252e-05,1.844933981594262e-06,-2.4449141183934463e-05,2.5766500130624777e-05,-3.170426586530052e-06,-2.1936375408551977e-05,4.145639077116744e-05,3.51044974040942e-06,2.8665037807195892e-05,2.843678056372141e-06],[3.72594358741976e-07,1.0861748664927717e-05,9.806785899297953e-06,-7.292134925812917e-06,2.73032317290556e-06,3.3522196067749894e-05,2.0216098402225195e-05,2.2006598054581463e-05,-1.7335625891318133e-05,-1.7626822211455148e-06,-7.74658896454216e-06,4.040878611982215e-06,-4.856486021388443e-06,6.988499942175677e-06,8.786050886013697e-06,1.863622626876483e-05,-1.4999232369549529e-05],[6.200547356040747e-06,1.0541516543852004e-05,7.965285362798662e-06,-5.830150032429513e-06,-1.8985392315909453e-05,-1.7401531562297937e-05,3.157413577778803e-06,1.4698675354393807e-05,-5.302297508770201e-06,-7.2494150449295665e-06,1.518042229263281e-05,1.8091671375607517e-05,-2.4577809997898797e-05,-2.672734696270861e-05,2.274496568494104e-05,-1.2655015829789092e-05,5.2597106627153275e-06],[-2.841292970391293e-05,-5.086970153265001e-06,-5.6560295174614466e-06,-2.4236337504159978e-05,5.807062418790165e-06,3.7645021134617774e-05,1.0463337821775905e-05,-1.7850825886230736e-05,-4.0171278324440225e-06,-1.6773992950239335e-06,1.2923854833301231e-05,2.4875990016579285e-07,-5.64302435714727e-06,-3.7854041366264672e-06,1.055363420263341e-05,-3.478878435720512e-06,5.643371307082981e-06]],"n_field_periods":3,"is_stellarator_symmetric":true,"n_periodicity":1}],"results":[],"front":null}')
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
