# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-3e9815c4342b on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-3e9815c4342b")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-3e9815c4342b","handle":"hf:student_qis3_2026","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.0,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.9999982868893567,-0.06052727635182405,-0.0007723247207667958,0.0021907154154212315,-7.175625299905009e-05,0.0006267546603640089,0.0003148542056642855,0.0001637933970738448,-5.861051539583353e-06,-7.210208591147065e-07,0.0],[0.0,-6.581982078522278e-08,-1.4909314820436798e-06,-1.662253950792603e-05,-0.0011112627979361334,0.0001214614448056906,-0.003032615341920616,0.0016799272084481408,0.0029257480353402543,0.011363342485236703,0.13364473137735275,0.06728658222029937,-0.014185956782287021,7.525324576541906e-05,0.002595684279936546,0.0002346507226029026,-0.0001407656416522189,-7.539598036989051e-05,-2.883581100076067e-07,2.442282896916082e-07,0.0],[0.0,-1.817046114279193e-07,1.8292443561239086e-06,-5.442601456109286e-05,-0.0005252422887271399,0.0009907825570623983,0.0001261726954346903,3.105141011288636e-05,-0.004033585712710749,-0.011016651392760174,-0.008578516192828059,-0.007025942001608942,0.0109407761497067,-0.003464646162716394,-0.0008087189149660996,-0.0016215063306701805,-7.662598517523972e-05,-0.00012571191702734932,1.396117857604962e-06,-1.4335999447847296e-06,0.0],[0.0,-3.253693485177869e-07,-6.079170123186926e-07,-2.2430423485839593e-05,-0.0001173973412952932,0.001004864226003461,-1.875577407382492e-06,0.002575266256824779,0.0008468185060170667,-0.001711763906272968,0.002802823411099532,0.0010872019693748305,-0.0016843263656772778,0.0016213891931342768,0.0011790147494906986,0.0006163517617718934,0.000428226984524436,0.00015162269908583836,6.445924255503723e-07,6.942283580863442e-07,0.0],[0.0,1.4218092957339934e-08,1.4351130154842098e-07,0.0001006730027003321,0.00014591386804828786,7.116656174445731e-06,-0.0009961162911992123,-0.00046083768834130883,-0.0007981305466951056,-0.001136828382941324,-0.000967313503837943,0.001892674708687259,0.0015076820099203996,0.0012760893637325196,-0.00027199817921569667,9.922446295059714e-05,-0.0003334561469974533,-5.904711554360961e-05,-4.3193884358875246e-07,9.056004450200508e-07,0.0],[0.0,-5.6891243673995536e-08,-1.937979367843188e-07,2.7817843848730314e-05,1.559528489699844e-05,0.00019652405934574162,8.217111308658705e-05,5.874399985503285e-05,2.6755590255473364e-05,0.0002680887469805321,-0.0002433498002007954,-0.00019905316695087154,-3.506705352997989e-05,-5.727384621494089e-05,-0.0002714282163686904,0.00017641073647662656,-2.2506988414119887e-05,8.774760764724202e-05,4.2757062739244324e-07,-9.378203956246385e-07,0.0],[0.0,3.522415454352874e-08,1.0840965515841457e-08,-5.145619993364795e-05,-1.2773927478975548e-05,0.00011334107633322012,6.901814066037524e-05,0.00011552896710599305,-7.954582428475246e-05,-7.879109223792864e-05,-0.00015471192013170526,-0.00039244758695724337,-0.0001988239416541674,-0.00014590825626110518,0.0003661658648286063,2.539161389699658e-06,-1.2586238107899843e-06,2.8519977227700022e-05,7.115874123093446e-08,6.212060751793355e-07,0.0],[0.0,3.344761526535321e-08,9.908425477994502e-08,2.3975753557318185e-05,2.5897476083272973e-05,2.0708141905920082e-05,-5.07733448524481e-05,-4.2678264452420086e-05,2.665707883797692e-06,4.522278103218077e-05,-4.066979000206706e-05,-9.974261267071754e-05,-4.348463469944777e-05,-6.17365777208123e-05,6.624035524447985e-05,-9.884679865212781e-05,4.2740213918562295e-05,-1.1370868198336597e-05,1.4401124158255846e-07,1.3002396361897125e-08,0.0],[0.0,-2.431259176070683e-08,6.808258139959054e-08,1.2717128342017013e-07,3.9278159867467675e-07,-1.326797208149597e-07,6.153934707252857e-07,-1.8510705485672597e-07,-2.7311372001634137e-07,-1.891849332575544e-07,-3.848973235456118e-06,-4.6033137703299703e-07,-8.560496743026525e-07,9.162375633328612e-07,1.2250121313744682e-07,6.612478465211619e-07,2.291246767004789e-07,4.286894008668824e-07,1.2871911296959153e-07,-4.0211073304392415e-08,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.20364960678019492,0.007048796806484608,0.005308885276929297,0.0017391848944990208,0.00016832004203524805,0.00035937059464354775,7.739001029750154e-05,-6.046587310948824e-07,7.332188489948672e-07,0.0],[0.0,6.07369400826427e-07,6.45631311441622e-07,-5.158930847308697e-06,-0.0006161120773473404,0.002388167042818992,-0.003308139108836475,0.00810377218962234,0.001886876025853337,0.012834189749749541,0.11178079831459237,-0.07931918291105826,0.009111013164827174,-0.0028884066621433944,0.0015886465499452037,-0.0014650758733877707,0.0005535102446816851,-8.692510951467886e-05,-3.0419774507988554e-07,-1.7780349310603682e-06,0.0],[0.0,-4.4362835729137365e-07,-2.0785229260160145e-06,-0.00010106565838316812,-0.00021249372268129096,0.0009663673970431462,-0.0016668158541846064,-0.0009280476271633997,-0.002356282344782584,-0.00809725494028599,0.013524764076300521,-0.002574373632584412,-0.0014143906655811704,-0.0011265043479161665,0.0010119906034066959,-0.0005640613694262954,0.0002447861300921262,1.821759153405579e-05,1.1917378189080773e-06,2.097359590113916e-06,0.0],[0.0,9.676158268060195e-07,1.8580655795318e-06,4.875237662790384e-05,9.350730797593428e-05,0.0009818104250256452,-0.0005408140662235053,0.0019214107741570982,-0.001982148126728058,-0.0010512940559014188,0.002644975875231011,0.0012435314516003604,0.00018345146363463408,-2.288016717695395e-05,-0.00023386674951618726,0.00042663578951474565,-8.079128209272517e-06,1.7549309841143666e-05,-5.938554240493935e-07,-1.8434001606633227e-06,0.0],[0.0,-3.853110683355331e-07,6.546320773282056e-07,-3.9894005451457985e-05,-5.879576000455761e-05,-4.333649621913928e-05,-0.0007541309470278868,0.0002960764326228415,-0.0007728658274072543,-0.0012566005471581333,-0.0010497416844721433,0.0002534716981560169,-0.0009595392419495814,0.0009660630147705052,-0.00045612526921486794,-8.31384049790884e-05,-0.00010013359162555867,6.561060668601596e-05,-3.3623472004434663e-07,1.2942454849603027e-06,0.0],[0.0,-1.624090099899248e-08,-1.8107221152603744e-07,-1.1151217183102683e-05,0.00010730923856081506,0.0001003350800760962,-4.6296062654952954e-05,-8.078222913599055e-05,0.0003125186000122382,0.00026116311306452613,-0.0011086545967027297,0.0004757173798450321,-0.00023852046782046467,0.00018115766927297394,-0.00024820857061386934,9.306592724134347e-05,6.941467153787446e-05,1.0712625842974482e-05,3.512393818592691e-07,-7.389906039246344e-07,0.0],[0.0,1.107579363242176e-07,-1.5277226807907776e-07,-3.589921162315674e-05,1.5829611994193038e-05,3.406495033743526e-05,2.177173868379491e-05,-0.00012725953415792507,-0.0002137793818771054,0.00019703080945047,-0.00034676805812229225,-0.00022246915108718724,0.00024483555026379617,5.332195379695112e-05,-0.00017669326588946223,8.437502839107232e-05,-2.0951425805236983e-05,2.4230033386830284e-05,1.808727201882733e-07,2.8989240191174127e-07,0.0],[0.0,9.932893284887656e-08,3.864134252398498e-08,1.6997340354428367e-05,-2.8783647816654966e-05,1.0451803169052554e-05,-1.3679948335839088e-05,-4.066007883992782e-05,1.4017671287794927e-07,7.25299511749488e-05,6.637387973890154e-05,-1.716221907556176e-05,1.649552969418855e-05,-8.449493279392714e-05,4.1417251531818486e-05,5.94730956857531e-05,1.955315929417859e-05,3.1342375437409154e-05,2.414775059869959e-07,1.600793266181205e-07,0.0],[0.0,-1.7274678495935273e-08,3.0336480616806946e-08,1.6329406097143065e-07,2.9744504414628595e-07,1.1698877806066641e-07,-7.727189915673379e-07,-1.7798921201065167e-07,-1.3461272037057472e-07,1.2216761719145188e-06,1.8568623628722438e-06,4.46316491482967e-07,1.1521284103357053e-06,1.3985662304446887e-07,8.375977631607245e-08,5.42072906918845e-07,4.395755895802423e-07,5.377570331833302e-07,1.512472677929561e-07,-1.906394928906729e-07,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
