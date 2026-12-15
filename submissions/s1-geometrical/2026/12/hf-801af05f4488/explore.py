# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-801af05f4488 on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-801af05f4488")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-801af05f4488","handle":"hf:Bi Tian (Jack) Yuan","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.9811635985078669,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.33218625403262775,-0.013937721371350529,0.00012798054848426016,-0.005191223369329452,-0.001475594733816348,-0.0009968091598045856,-0.0001738882061713125,-0.0001242867045492669],[-7.566686616545947e-05,-8.170492035087352e-05,-0.00015385759036919152,-0.0007860301208463408,-0.00216423621995651,-0.0007975581269805596,0.005862633104029084,-0.06673786282064618,0.2382681553391426,0.07226959495092057,-0.04326750054834385,0.0021961894673268364,-0.00016734204749245022,0.001058364416441337,-0.0005392777994513499,0.00012806638129013242,6.037337959002415e-05],[-4.3007052330303167e-05,-7.090664196786838e-05,-5.915388272868487e-05,-0.0005857819019199095,0.0009138463776734009,-0.0018679427985404948,0.014581737723566211,-0.01029931913079817,0.017106762688042718,0.02697456105981766,0.0006311755439642879,0.00942947670764573,-0.0025811592012907735,-8.519059149260482e-05,-0.00017734748574256128,6.903001043931804e-05,-3.337713975277209e-05],[-2.6455459483757767e-05,3.0403170483611674e-05,4.1555859748923283e-05,0.00034145198778030053,-0.0004425885448732713,0.0007898068921498434,-0.0008627191907841428,0.004244233198486499,-0.0038713242181078367,0.0066926441371471974,-0.0048243893804658785,0.002703486597943139,-0.0015865540496008245,0.00038935051010617047,-0.0001773690331586822,4.711298878329591e-05,-1.9359042923554897e-05],[1.7071719962588787e-05,-2.092275646166972e-05,8.885816295106102e-05,-0.0002201838392205237,0.0005258348737437016,-0.00033550666591875575,0.0009184080826753667,0.0007958588999954432,-0.0009501635889426242,0.001025706443590054,-0.0015804811837060765,0.001141875416842432,-0.0010113032129846716,0.0001243455593818902,-0.00010624108347273391,2.7349440735793603e-05,-1.220623588470673e-05],[9.535093256717018e-06,-1.640236791908074e-05,8.176737738321973e-05,-6.586160243732538e-05,0.00020438823478500885,-0.000268841282418929,0.0003490845675994513,2.844958321054794e-06,0.000299989067704285,-0.0008986376373397426,1.0768761999516275e-05,0.0003561532290308877,-0.00010967040246477796,0.00014197061474393975,5.9664600847761454e-05,1.6123508299279144e-05,9.585734529879488e-06],[6.376049681039031e-06,-5.375880255868302e-06,4.72776894122087e-05,-4.6967929796946094e-05,0.00011129451818293388,7.774876705126523e-05,-7.173469684862638e-05,-0.0001992200036143593,0.00011782989960990233,-0.00039280205455510884,0.0003661697796881108,-5.3766402039330985e-05,0.0001432340480861092,7.633831029945467e-05,5.1106687063191756e-05,7.571225810902471e-06,6.259719677334413e-06],[1.6134696191284357e-06,5.87868843418117e-06,-7.0551090721679415e-06,1.5850901047303944e-05,-1.639451023847101e-05,2.595162398843263e-05,-7.246884460575901e-05,7.054382790686675e-05,-4.194184052330861e-05,7.054382790634556e-05,2.9284753490213043e-05,3.1952608034693655e-05,1.057766176290664e-05,1.609252389687016e-05,3.0559976127648503e-06,6.102485091364037e-06,1.4975990059994681e-06],[-1.3580631270269917e-06,-5.909321746865948e-07,-5.78332640341669e-06,3.0020023022183984e-06,-1.7331899985273332e-05,2.5842443767970725e-05,-4.71129887826234e-05,5.608307471078765e-05,-0.00012806638129052184,5.598302316155609e-05,-4.711298878281368e-05,1.1753040305043805e-05,-1.7331899985233094e-05,-8.2498003768437e-06,-6.376049681022623e-06,-3.0820749651637406e-06,-2.3456175935367023e-06]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.36017535758851144,-0.0055442954301781365,-0.0007058012412305117,0.0008097350222513872,-0.0017449479262772452,-0.00011455352568288786,-0.00019982174812041095,0.00010840666324025829],[4.3407278750322175e-05,0.00010975074240493257,-2.6648891073666246e-05,0.001008576844173523,-0.0010457448831711154,0.0072856584453023605,-0.01345226494707581,-0.06106294661889094,0.24086157327054758,0.023625904712656336,0.04015756097088476,0.0006197711631043919,-0.00403032550134828,-0.0006569790261173952,-0.0006414099314107897,-0.00010975074240320883,-7.606937964311106e-05],[4.711298878149159e-05,1.7870537874958486e-06,0.0003893505100652567,0.0006183887103041683,0.002872096343568208,-0.000557451122187019,0.023965968535944918,-0.01862133195211926,0.02311912479980979,0.01780220256902232,0.026295281958297,-0.006148576035848647,0.00019903394833741496,-0.00020136335132319217,-0.00037332414049068795,7.434348777049384e-05,2.8776240568424627e-05],[2.8575472166869307e-05,-2.8015120256780047e-05,0.00023615302173177826,-0.0003384550586058927,0.0017012018975023507,-0.00017358211584857526,0.001295133456725387,0.00407255302641545,-0.00333996826262685,0.002117492301436434,0.00033708080711564707,-0.004135169204064659,0.0018736105499152368,-0.00011771246425854296,0.00023615302175330466,4.470514012661129e-05,2.8040144525301536e-05],[-4.903745363924314e-06,-5.890536692041613e-06,-6.751175443132526e-05,-0.00012922384952573172,0.00048519644543709907,-0.00022262781762875323,0.001399292245642667,0.001180625941424478,-0.0007609224813556472,-0.0008375098367519719,5.5341968606177935e-05,0.0002498642580342251,0.0007971421279025654,-0.00019626259808849062,0.00014323404807423375,-2.6455459483822172e-05,1.6945985258626364e-05],[-1.0512328732062722e-05,-7.754839045617265e-07,-8.687584167741365e-05,-5.5620490900503427e-05,-0.00023615302173820988,0.00020347198804711092,-0.0004852502659547559,0.0003032848043179139,5.0806613602140324e-05,-0.0005064725323273167,-0.00023427779690349216,0.00015828470384513107,-0.0001226389092437143,0.00011070239772881531,-1.6306608567452463e-05,-1.0218421678760722e-05,-1.0291303466950503e-05],[-6.376049680979831e-06,-3.072845295726423e-06,-5.269286156414288e-05,-4.011888044433196e-05,-0.00014323404808542546,9.914827478109079e-05,-0.00038935051003651156,0.00029812371018490586,-0.0010058343110877423,-0.00024861875971086484,-0.00038935051001038283,0.0001730166939230201,-0.0001432340480841261,4.352772942293791e-05,-5.269286156320788e-05,7.4490713764949644e-06,-6.237208981620311e-06],[-2.2344880937356763e-06,-5.87329174815594e-06,-1.0042571073111854e-05,-1.0662923311366267e-06,-2.7809202522182673e-05,3.568452978511368e-05,-7.76761867317886e-05,9.71281299163335e-05,-0.00021114576688496453,5.96203031590041e-05,-7.767618672994084e-05,3.2290515826445364e-05,-2.8575472166975355e-05,-1.3923615742214691e-05,-1.0286812853191164e-05,-5.346362809136025e-06,-3.867269619384572e-06],[2.345617593530425e-06,1.5535976206808951e-06,6.376049680979351e-06,4.501660047074505e-06,1.733189998487905e-05,1.6279863073381095e-05,4.711298878022246e-05,5.6166310964914724e-05,0.00012806638127263906,-5.294131161749264e-06,4.7112988779886696e-05,-1.7766212358994836e-05,1.733189998497293e-05,-6.279833123132863e-06,6.376049680967896e-06,-2.4653395926904906e-06,2.2449788051601297e-06]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
