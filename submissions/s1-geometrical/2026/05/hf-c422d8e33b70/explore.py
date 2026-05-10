# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-c422d8e33b70 on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-c422d8e33b70")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-c422d8e33b70","handle":"hf:phanerozoic","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.9719871416539714,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.31906629959391347,-0.00499066925532476,0.001647658677749546,0.00031142884505222165,1.3376872077325849e-05,0.0003268055507585145,-6.317748232555387e-06,9.916164163355686e-07],[2.1090399870412193e-05,9.235026297956126e-06,9.035007692930342e-06,2.5757354606007946e-05,0.0001842818011438801,-0.0019359218532355206,-0.001997200454865106,-0.05881107699843257,0.23765890919992427,0.07056394018718343,-0.035126897588469305,-0.0012277853720081304,0.0046842022780384344,7.978185957172465e-06,-0.0003500687813311186,-8.074338355336803e-06,-9.491099013686476e-06],[-1.9684505600256225e-05,-8.79038962247608e-06,-8.761572944508805e-06,-5.088552766813064e-07,0.00010193773469876241,-0.0008678388869645408,0.008839259018186989,-0.006191836840309539,0.013085354663847727,0.02471072091491404,0.006145621188067268,0.006306892052496753,-0.0003479866883705131,-5.957173696487062e-07,-3.1764699422300724e-06,2.0767236957136353e-05,-8.367099760673926e-06],[1.8759665818631652e-06,3.0040539941943042e-06,-1.0224464319846263e-05,2.136258174133888e-05,-0.00022986320793526473,0.001864464805219232,-0.0028675027933479486,0.0032416895551763965,-0.0032078867372679516,0.0029243369029778887,-0.005697214206802182,0.0009285227084141593,-0.00026835769668008216,0.0004446331389434294,-1.7481544517545336e-05,3.2758669007440897e-06,2.151247575616688e-07],[-8.519834064695603e-06,-1.0710581974860885e-05,-1.236812776674509e-05,-5.322041423944429e-06,-0.00014752309360757958,-7.006712602609617e-05,-4.148822763040232e-05,-9.598037309608158e-05,-8.801344297795446e-05,-6.99266666567495e-05,-0.00014970222806460657,-0.00016159956788173042,-0.0007586094361140768,2.036646252814642e-05,3.3886737636060705e-07,1.4183734646076512e-05,7.176226725679222e-06],[-1.1453847938972965e-05,6.240051993769912e-06,2.5521924160391665e-05,-6.307474852746371e-06,1.257387879127585e-09,-1.811952161777024e-05,-1.03593553993639e-06,1.1749351060053944e-05,-1.2265261292876222e-06,-8.886999040108467e-06,-1.4547544761735884e-05,1.6926982114659516e-05,-2.4286845051256046e-05,1.842762067835624e-05,-1.1868953183712299e-05,-1.4492924333257565e-05,1.3781691442952432e-05],[1.593553584363044e-05,4.0414795141338824e-07,1.17934810363036e-05,8.3077230877574e-06,2.5735947396377246e-06,6.373573689939705e-06,1.1057109947529926e-05,-2.091412257531753e-05,-1.1495942274123002e-05,2.9154106907805294e-05,1.2044026541269859e-05,1.5731301239650238e-05,1.6630922815405587e-06,-6.828481651306867e-06,-4.228461708772003e-06,-2.572163408171902e-05,-2.1433014089900067e-05],[8.101829229016814e-07,1.1673922031826494e-05,7.073741212794808e-06,-1.5549676654653894e-06,1.0608114310888115e-05,-1.8426165797683975e-05,2.267335079021782e-06,-1.8258798107532878e-06,1.5486962172641705e-05,5.05365020387594e-06,-1.760600919899977e-05,-2.932980221581316e-05,-5.363949496087039e-06,5.758756567100194e-06,-3.52807174031015e-06,7.484605541210614e-06,3.1480121610322544e-05],[1.1547351001715626e-05,9.03830556441414e-06,2.649459155400481e-06,1.6240554163919885e-05,1.7616278395949664e-05,1.6714135788539053e-06,-1.616157742305461e-05,-1.7458635768015204e-05,8.764147576834495e-06,1.9739130057452508e-05,-1.3245768087313056e-05,-5.535674130299666e-06,-1.213755344623717e-05,-2.8550492730778357e-06,5.948340634615209e-07,1.0372050708673173e-05,-3.306360091904887e-06]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.36367551860636976,-0.010376067168442586,0.0009142103023280992,0.00010110892912050844,-2.6961493661250712e-06,1.3027332173713814e-05,9.06525712352564e-06,2.374068673297981e-06],[-1.0614574877842126e-05,2.5450909299659686e-05,5.005193917188678e-06,-6.36543225170298e-06,-0.0002027791297127567,0.002574611169921683,-0.012777910165481025,-0.056376161398378456,0.24741915180880675,0.012391701941980932,0.03467549039476429,0.0003484977530135891,-0.000275003598411006,-2.465693296804001e-06,-1.5308249156922314e-05,9.073779207194142e-06,5.75825119125827e-06],[2.553273538350782e-05,-7.495370859633656e-06,-1.872486225027214e-05,-5.6421732919907445e-06,0.000628691349371682,0.0001478749963649054,0.021250354186319587,-0.009516206964516764,0.02356697291816056,0.018103220554832097,0.03170209003139599,-0.0023656853266840567,-0.0002105790625542667,1.2669232388732193e-05,-2.5702388338560872e-05,1.7761268441589132e-05,2.2995316656503504e-06],[-5.712263178401893e-06,9.342564638021006e-06,1.0082022031954897e-05,-2.011842266024777e-05,0.0004184002898681093,-0.000932353915451352,0.002472221661983235,0.0018980032443270368,0.0025559864727443932,-0.0005951224211406207,0.004038279361465522,-0.0021406296596192705,0.0006533479881125252,-1.327833196090321e-05,-1.944158501791503e-06,1.2420337440951884e-05,1.3673958021584278e-05],[-2.2406573822354197e-07,6.9634633133094615e-06,5.882563046051302e-06,2.3574784882030895e-06,0.00034379474337470784,0.000325622968480482,0.00013958365613316826,-1.3381568479910362e-05,0.0005537276732076763,3.611636239681735e-05,-0.00015266953282848974,0.0005592116708620279,0.0002232707298335989,-6.97235435748184e-06,1.2632620627218102e-05,-2.118487469696462e-05,-3.5800863597314404e-05],[2.6172780017418653e-05,7.721114908201865e-06,-8.383260206221444e-07,3.4984820702893346e-06,8.536450791666712e-06,-7.725342713286903e-06,1.0483425810218758e-05,-1.2940870257481185e-05,9.964509802961707e-07,-2.2972908861963e-05,2.3844401165751694e-05,-3.1435712857803644e-06,-2.0733571508076476e-05,3.882576894544291e-05,2.7942807255376312e-06,2.6606344881688392e-05,2.7392655220576705e-06],[-9.673476863313506e-09,1.0026648208266368e-05,9.248733141757949e-06,-7.246531513126887e-06,3.1576941215992182e-06,3.130697072775179e-05,1.8625064402366563e-05,1.9751020217170776e-05,-1.5991973173039824e-05,-2.046129180244648e-06,-7.084248805094752e-06,3.825548927124575e-06,-4.059362031327889e-06,5.575942198801327e-06,8.225535646797298e-06,1.729708987139526e-05,-1.3898408763265987e-05],[6.256868124613585e-06,9.612491634657944e-06,7.004446760108231e-06,-5.609581054480514e-06,-1.724001557820328e-05,-1.6353985301961484e-05,3.0145121972821033e-06,1.3191176159206645e-05,-5.136860024775999e-06,-6.672934524215534e-06,1.4427541585855728e-05,1.74323095763917e-05,-2.3353037631462618e-05,-2.439242453379171e-05,2.0817294674239187e-05,-1.235456875576441e-05,5.058641675161029e-06],[-2.6320794323915452e-05,-4.519393230187711e-06,-5.183497427194006e-06,-2.219247200070136e-05,4.938567805370394e-06,3.558612571885819e-05,9.591776724475717e-06,-1.642396135844653e-05,-2.9319633134206224e-06,-1.418932951106664e-06,1.2083032498703948e-05,5.889144899004679e-07,-4.914758997103757e-06,-3.761831176917292e-06,9.848559290130216e-06,-3.305854748132131e-06,5.1933442278155245e-06]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
