# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-4f166940e8a5 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-4f166940e8a5")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-4f166940e8a5","handle":"hf:jindongdong","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.7140015331578284,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.055939841403510424,-0.008612671560978662,-0.0018381175500438056,-0.0020273825834204147,-0.0004128520579210543,-0.00011132877841186283,-5.696045382440782e-05,-5.09851476483262e-05,3.864670008413649e-05],[2.3841099895241863e-05,4.6086880744035096e-05,9.787845017468898e-05,0.00019582727608987634,2.7939342143046806e-05,0.0019825041415279733,0.004606397061429764,0.0014004114342985536,-0.07502947857438186,0.10078397971296287,0.006262667486982275,0.0036151863047360158,-0.002179286214629677,-0.0011251567127654645,-0.0003020609833402477,-0.0001451547003246519,-0.00012960484259693855,1.2979199103791355e-05,-9.96309759924125e-05],[-1.4873685966889123e-05,3.363483971629034e-05,1.6449948864893943e-05,-2.118165687100033e-05,8.29600447720759e-05,-0.0005414544650391333,-0.004600265260036016,0.0036853292633373938,0.025300998562626152,-0.017820194993952796,0.007014608344939478,-0.004304754004692498,-0.0021579341698476006,-0.0005672922074501307,-8.69360904209187e-05,-0.00024892821632049536,-6.473931921699106e-05,-8.468457677506627e-05,-6.159374019263238e-05],[4.848746173318637e-05,5.676147107091181e-05,9.796211430133886e-05,0.00015016867700925595,4.2908252925761894e-05,0.0006820518157661185,0.0016695872152859993,-0.0018509314964433093,-0.006250919593271525,0.0016442661581950752,-0.00013325861059298457,-0.0005566943215574496,-0.0008782944420814359,1.9921481085932116e-05,-0.00012565935947070271,-6.809130975632024e-05,-2.6979537023784403e-05,-5.970781153002131e-05,-1.3186101873767823e-05],[-1.2310006510109296e-05,-6.17256019976067e-05,-1.845015008905453e-05,-0.0001389232418258266,-1.659438954833886e-05,-0.000408171444488378,-0.0004981915109043835,-0.0004036313362620237,0.0019542768461649936,0.00038296849957110066,0.00023419116315189615,-0.00039330843305038937,-1.5486956611239346e-05,-0.0001911777680272368,-7.365136133692508e-05,-2.4411647721098197e-05,-2.952735894130237e-05,-3.0367719090095536e-05,-6.545804031209742e-06],[-1.3869954210656647e-05,-3.101216156344593e-05,-7.033609565208118e-06,1.9449423699660063e-05,-0.00020353840339227568,-0.00022051714512599685,9.808530395957618e-05,0.0002583166598530075,0.00012511756902649932,2.702290639826877e-05,8.531972549791344e-05,2.697417380395518e-05,8.925072981700552e-05,-9.043841215405961e-05,4.363255015509963e-05,5.160399223537628e-05,-5.42866808598223e-06,-3.555983760783728e-05,-3.319919424445344e-05],[-9.276523571126232e-06,-2.820374802130438e-05,-4.200234731124271e-05,-2.2779541266380207e-05,-1.145651509456334e-05,2.512193820722067e-05,-0.0001593265710275975,1.5840674894185504e-05,-0.00011374084713403109,3.652189326872701e-05,-9.892769418707071e-06,-5.766339929456518e-05,-4.028600557113259e-05,-3.9709158365306493e-05,3.162624322228319e-06,-4.849174134712881e-05,-1.653006302871549e-05,1.0567606205356574e-05,-1.6782828221364e-05],[1.2706003168760776e-05,-1.6928545216859214e-07,7.661292774480967e-06,-7.121268244042334e-06,-3.246033493017314e-05,4.6592735593768796e-05,-8.95972121144347e-05,9.85226293604502e-05,5.798403114259132e-06,-2.3699229612774806e-05,3.6946884608568514e-05,-6.467872846345056e-05,1.0345406524309285e-05,-2.654951990548129e-06,9.917915482770202e-07,8.560656925687331e-06,4.467798015693129e-06,-1.5644912401811437e-06,1.5559039859223445e-06],[7.268636694298809e-06,-6.753704148062373e-06,-2.162723551814493e-05,7.514430559843636e-06,-2.487885575107047e-05,3.489534040714547e-05,-5.49380405724563e-05,7.998963799096928e-06,-1.2636640475044921e-05,9.834251308960837e-06,-1.5158189105880592e-05,-2.9386205879299848e-05,-1.5719063115609877e-06,-9.646021547350158e-07,8.619468222422738e-07,-2.228721490680929e-06,1.1332603039948539e-05,1.602311220974559e-05,-9.810721417538755e-06],[1.1622063933114458e-05,2.2549659182059165e-06,-1.748688583335e-05,2.9650575876986677e-05,-7.116801461410475e-06,2.3971033309528216e-05,-5.6313837379094106e-05,-3.449436147125235e-06,-2.0411711503881e-05,1.4798239176398531e-05,3.601429709091834e-06,5.3804262914430854e-06,2.2225735203367636e-05,-7.536294377755835e-06,-4.267334021596916e-06,5.5501361859626266e-06,1.4538746703953076e-05,4.4610767692514786e-07,-1.0211397564115595e-07]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.13576768547686205,0.015153087644056325,0.002028524187029104,0.002403583496689499,6.25237220269039e-06,0.00023698172833757158,6.115203603679856e-05,4.422003153045011e-05,-1.222491764016169e-06],[-6.391991027271762e-05,3.103319191562791e-05,-5.852372313905005e-05,0.00016920146973897665,-0.0003099158039112223,0.000750067526205909,0.002711824308624995,0.012994657519260416,-0.06093024758396512,-0.14205465611740745,-0.007271301969862594,-0.003645523053919327,0.0028639442383874545,0.0002963195278507509,0.0003893087471020706,0.00012291015169509136,0.0001196308856804814,5.55249776702535e-05,4.9125070757541876e-05],[5.757348048540518e-06,-3.7424699962890586e-05,-4.357262515477511e-05,-0.00032476243176257034,-0.0006631691302959299,-0.0017555373485089979,-0.004603231428139281,-0.009128120481682744,0.00825343370932137,-0.0016500202227968414,-0.0019614189855384377,0.005730840466028676,0.0013428293907326017,0.00021437855927432877,-8.502685554514876e-05,2.307693914793292e-05,-0.00012215140031680713,-2.1255960320191795e-05,-4.6707277795670526e-05],[4.38018165866759e-06,1.1237695730451971e-05,6.154237767173267e-06,-4.505472883923671e-05,4.015667276792099e-05,-0.00017946790526728897,-0.00082822320884425,-0.00403396238147584,0.000671887384123641,-0.003805904577990163,0.0014873142907443524,0.0014277895903991107,0.0016565423793515957,0.00012702274149586917,0.0002580126526117946,-1.8596265805384536e-06,4.280914552387777e-05,3.9121177514647425e-05,-3.599058045376299e-05],[1.9213920464898055e-05,2.3043110403164295e-05,1.0070693756092857e-05,-6.157236530014965e-05,-0.00021789391019104277,-0.0008285594530335341,-0.0004024708416367211,0.0005344730071147847,-0.001194702423620027,9.235735067209787e-05,0.00010806406836995983,0.00017578028360664208,2.4062263936982832e-05,7.288309099952766e-05,-7.327614383239664e-05,-2.7063754577368822e-05,-4.448090615351773e-05,1.4257176488226617e-06,-4.8431800711556186e-05],[7.46277707092623e-06,1.2585802263697682e-05,0.00012150145230003056,9.918338732436792e-05,7.718832118468197e-05,-3.311296214560975e-05,0.0003900978949052731,-5.2727448417838816e-05,0.000215213342718146,-0.00019259936899608074,0.00020860345869748597,-0.00013095454153992235,0.0001452066572622225,4.614507903579438e-05,-2.2773473836659447e-06,-5.34315854427819e-06,2.916864521736308e-05,5.507163324753852e-05,-4.2275346932889546e-07],[-1.5962392260026605e-05,-2.8467730031075173e-05,-3.618282080796336e-05,-7.730643470176969e-05,5.024255115759215e-05,9.115692012042287e-06,-4.00027090337387e-05,-0.00012781656904552524,-0.00010525741746447445,-0.00013323360227886766,-8.726595094894251e-06,-2.107138029142437e-05,1.5624051189910365e-05,4.291156743868133e-05,-3.611357455498068e-05,3.300372486331216e-05,-4.1634977521139366e-05,-1.4686335380761926e-06,2.1477351916656502e-06],[1.627263074467219e-05,-3.883056506506995e-06,2.104941156510918e-05,-2.6541913280875115e-05,9.676334382614857e-06,-4.232192875816927e-06,-2.7731595067840976e-05,9.737349196990219e-05,-2.7064851543457157e-05,9.399377749968103e-06,1.8781254468702242e-05,-3.0015673746796977e-05,9.258689724944506e-06,-3.208396311777028e-07,3.1129454982914026e-06,2.631925635098868e-05,2.6254213870595516e-05,1.2342703946053648e-05,-3.946385316660471e-06],[1.2045317035831163e-06,-2.3743503758116435e-05,3.365386627122921e-05,9.621889564025816e-06,-5.343298499754472e-05,-4.0676853360383464e-05,1.3291570002946204e-05,-1.5158247773273405e-05,2.1963056137735915e-05,-4.159264316545193e-06,3.280189145565985e-05,-3.3625288033437077e-06,2.5198904397360872e-06,5.355464949434135e-06,-2.5669213624341484e-05,-1.241593925469979e-05,-1.3036742687611875e-05,9.06403605665832e-06,8.241756830923545e-06],[4.605656252281282e-06,6.702688490809723e-06,-1.1538788478819484e-06,2.4557479301878967e-05,-9.923345477639196e-06,-2.397802701933994e-05,-9.229761795206346e-06,-2.3852189637296654e-05,3.1566203835299275e-05,5.398728244728358e-06,1.555899936753754e-05,6.489288114754693e-07,9.875438478368702e-06,-4.68581944275504e-06,-7.3794327528963585e-06,-2.3074702369937607e-07,1.344287933544021e-06,3.891285504848718e-06,-1.7288099273643233e-06]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
