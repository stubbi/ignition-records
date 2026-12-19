# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-51bfdb663d26 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-51bfdb663d26")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-51bfdb663d26","handle":"hf:QingZhuMengXiao","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.7107785785908072,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.05586713895092415,-0.008597648847785272,-0.0018448307004859529,-0.002031550514465858,-0.00041456519710032785,-0.00011115526350594017,-5.716303253470948e-05,-5.5685194659075446e-05,4.137934170666251e-05],[2.6414104204597613e-05,4.397977314809211e-05,9.662662368146642e-05,0.00019469736973415927,2.726409297912857e-05,0.00198360634117446,0.004598781826874911,0.0013529969049958335,-0.07513055774685312,0.10081097495502547,0.006214686385741222,0.0036122388490989654,-0.002182716556550856,-0.001127192444082174,-0.00030552311976504926,-0.00014318013384643342,-0.00012838079355161606,1.0100786371179575e-05,-9.950494566697558e-05],[-1.7702849893520633e-05,3.2789564125266114e-05,1.6449948864893943e-05,-2.1005225366830557e-05,8.384429841126422e-05,-0.0005431231682944203,-0.004598357503721203,0.0036919468520278985,0.0253078489028945,-0.01782873753650163,0.00702113938003933,-0.004307088891804678,-0.0021689102566523626,-0.0005720935023862247,-8.61409165041601e-05,-0.0002497749013541515,-6.443841370319735e-05,-8.23336558309162e-05,-6.365815157177704e-05],[4.736971483239342e-05,5.5910724637867965e-05,9.796211430133886e-05,0.00014986456233675286,4.2320358399799484e-05,0.0006830724908487316,0.0016707098012835127,-0.0018400525524788637,-0.0062627465656046955,0.0016347038149146004,-0.00014078457869887444,-0.0005526239629543237,-0.0008731423034190259,2.082153135726881e-05,-0.00012545209014443976,-6.794951689139317e-05,-2.6979537023784403e-05,-5.90017424531122e-05,-1.3586165745093282e-05],[-1.3229203643268194e-05,-6.016504779856771e-05,-1.845015008905453e-05,-0.0001389232418258266,-1.630790274905667e-05,-0.0004077553196495556,-0.0004977083966786142,-0.00040298595412622737,0.001959450959196893,0.00038209524995395515,0.00022800355932418374,-0.00039752335527728263,-1.6358966177321778e-05,-0.0001923848476708495,-7.415439624762233e-05,-2.4411647721098197e-05,-2.9113283704831784e-05,-3.24639196378398e-05,-5.601106757609415e-06],[-1.3364864191738804e-05,-2.982802737968108e-05,-7.861896713664294e-06,1.9449423699660063e-05,-0.00020308252760560544,-0.00022056263160326613,9.699333274816665e-05,0.00026001483942169386,0.0001261532536941698,2.4436248899068285e-05,8.702858537045447e-05,2.691494641099127e-05,9.010214096360132e-05,-8.83216498157785e-05,4.459060858621943e-05,5.160399223537628e-05,-3.8161069047611856e-06,-3.390573000147128e-05,-3.3139629388419273e-05],[-8.907666326607447e-06,-2.992129666668001e-05,-3.925693770810106e-05,-2.2779541266380207e-05,-1.145651509456334e-05,2.512193820722067e-05,-0.00015937269157772978,1.533612942254512e-05,-0.00011418739985672924,3.5505547233272165e-05,-1.0652684006509086e-05,-5.7313915907220555e-05,-4.162871448120379e-05,-3.960824056748833e-05,3.162624322228319e-06,-4.8205483893995894e-05,-1.474380931291339e-05,9.992287453344112e-06,-1.9270638097437275e-05],[1.4221324388882355e-05,-1.171594535340682e-06,9.239136806773701e-06,-7.085628338082591e-06,-3.246033493017314e-05,4.6592735593768796e-05,-8.95972121144347e-05,9.861005413810197e-05,5.3184490505498815e-06,-2.3552841963353723e-05,3.616772917462897e-05,-6.467872846345056e-05,1.0345406524309285e-05,-2.654951990548129e-06,-7.832065200889803e-07,8.560656925687331e-06,1.7095447159727564e-06,-3.3467702197755073e-06,3.8159512266960335e-06],[6.201316794441422e-06,-6.762238071643252e-06,-2.238055224166757e-05,7.514430559843636e-06,-2.4925708068262236e-05,3.489534040714547e-05,-5.487742868681486e-05,7.998963799096928e-06,-1.2305237676758783e-05,9.724034636092433e-06,-1.5158189105880592e-05,-2.9386205879299848e-05,-1.601603833344622e-06,-1.1426562233773204e-06,-3.542301598832065e-08,-2.228721490680929e-06,1.2795494340814218e-05,1.6194383557555784e-05,-9.944802724001055e-06],[1.1715950721741058e-05,-6.125452525108785e-07,-1.7960447408896377e-05,2.965200464012753e-05,-7.116801461410475e-06,2.3971033309528216e-05,-5.6313837379094106e-05,-3.449436147125235e-06,-2.073814402609791e-05,1.4798239176398531e-05,3.601429709091834e-06,5.3804262914430854e-06,2.2225735203367636e-05,-7.536294377755835e-06,-4.267334021596916e-06,5.656172073186199e-06,1.298101945372042e-05,1.5621668132039865e-06,9.179414381838094e-08]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.13611799055465212,0.015176736560395697,0.002026327769696266,0.0024082715931215007,8.053114983399838e-06,0.00023670751286116611,6.060396490179159e-05,4.6803511758300415e-05,-2.114145116568752e-06],[-6.16377541781358e-05,3.087953632857894e-05,-5.8299857111611325e-05,0.00016930687542862383,-0.00031181540523166155,0.0007520098646471331,0.0027126754283422344,0.012979529720250804,-0.061047946349612345,-0.1423081324743376,-0.0072818983577085765,-0.0036555594481937214,0.0028628534474095056,0.00029335189055205844,0.0003869260093025921,0.00012330612281438112,0.00011887649658597975,5.590095104500771e-05,5.1651654001933356e-05],[2.9519262146909774e-06,-3.838018903305724e-05,-4.354214942073249e-05,-0.000324515117308597,-0.0006621022607186207,-0.0017577936524766134,-0.004614195711157842,-0.00912135614709092,0.008194881470599432,-0.001654333946085592,-0.0019900700881028324,0.005735679548773549,0.001348436915412765,0.0002136411154461505,-8.403469401053368e-05,2.2586956152564646e-05,-0.00012215140031680713,-2.1585863076483397e-05,-4.679210100441493e-05],[2.8067056571206313e-06,9.748485648174911e-06,6.154237767173267e-06,-4.542581936050359e-05,4.1339945723548103e-05,-0.00017953792998263115,-0.0008279652147921429,-0.004029948419571697,0.000666148934139165,-0.0038000942763664262,0.0014929670229745277,0.0014245386536007236,0.0016575971188624494,0.00012864856808701377,0.0002578822633899529,-2.119752285388717e-06,4.280914552387777e-05,3.4596174553997584e-05,-3.557231666353223e-05],[1.7470887084111683e-05,2.0253823968400048e-05,1.0070693756092857e-05,-6.157236530014965e-05,-0.00021848934451861122,-0.000827846924534053,-0.00040206795765152485,0.0005322529816249277,-0.001194621636851792,9.442173824604467e-05,0.00010525156828392094,0.00017711193883997327,2.0606213322736912e-05,7.285857089373798e-05,-7.399199001462798e-05,-2.716522793034451e-05,-4.411670734859056e-05,2.1239301360710476e-06,-4.529204136400157e-05],[7.015590581102644e-06,1.342322313991154e-05,0.00012061361380659032,9.918338732436792e-05,7.71997902427697e-05,-3.397091735460998e-05,0.0003897527531611576,-5.4093518007539734e-05,0.00021484502650773505,-0.0001962435339067877,0.00021233456036973738,-0.00013234027906134028,0.00014777893720453172,4.5342626170904265e-05,-1.7221350151358358e-06,-5.34315854427819e-06,2.926070198601728e-05,5.40068136857161e-05,-1.2935050776016251e-06],[-1.662734915923574e-05,-2.9830679713844577e-05,-3.6861945265971086e-05,-7.730643470176969e-05,5.0192900550718954e-05,9.105390971517709e-06,-3.93840173005914e-05,-0.00012857603422579864,-0.00010444320444501284,-0.0001324990099670186,-1.1302546177943731e-05,-2.1299723682651965e-05,1.5197783897984597e-05,4.291156743868133e-05,-3.611357455498068e-05,3.300372486331216e-05,-4.0848202908557496e-05,-6.516108863082176e-08,3.2324346223892233e-06],[1.7019259331437276e-05,-1.60421050374694e-06,1.841177421284511e-05,-2.6541913280875115e-05,9.77658737515179e-06,-4.232192875816927e-06,-2.7631461413757486e-05,9.737349196990219e-05,-2.7039271538016874e-05,1.0176390739020336e-05,1.9062950232199026e-05,-2.9720812367645152e-05,9.258689724944506e-06,4.994956327218096e-08,3.1322970672217144e-06,2.631925635098868e-05,2.886975919698949e-05,1.1822652066422575e-05,-4.56027910647655e-06],[1.9605938179923589e-07,-2.424896325426758e-05,3.5045389846274444e-05,9.621889564025816e-06,-5.343298499754472e-05,-4.0676853360383464e-05,1.3291570002946204e-05,-1.5158247773273405e-05,2.1963056137735915e-05,-4.159264316545193e-06,3.280189145565985e-05,-3.3625288033437077e-06,2.5198904397360872e-06,5.355464949434135e-06,-2.5669213624341484e-05,-1.241593925469979e-05,-1.4816249349752199e-05,9.57891149203653e-06,7.786309826667827e-06],[3.965981110262164e-06,5.590589787166802e-06,-1.7008631881722928e-06,2.4557479301878967e-05,-9.923345477639196e-06,-2.397802701933994e-05,-9.229761795206346e-06,-2.3852189637296654e-05,3.15605094627947e-05,5.398728244728358e-06,1.555899936753754e-05,3.6947169607248426e-09,9.875438478368702e-06,-4.68581944275504e-06,-7.3794327528963585e-06,-4.825329823818387e-07,-8.018246679678929e-07,3.5415374387328423e-06,5.305811778548791e-07]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
