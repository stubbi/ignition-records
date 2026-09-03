# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-1837a7b3d960 on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-1837a7b3d960")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-1837a7b3d960","handle":"hf:Elahehkazemi","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.5409074274105575,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.99948775283206,0.031662859089677364,-0.020624614599202923,-0.001212454389129198,-0.0011982191772405167,-7.670029392964353e-05,8.618865023896206e-06,4.086575225686208e-07,-7.706172829208454e-07],[1.0592122834451035e-06,-5.191408478984642e-06,-9.733361298789726e-06,-0.00011179847338808196,0.000945519371957863,0.0028511180757446013,0.012476710935722205,-0.08341179991100621,0.11300612789779373,0.003991634663652903,-0.005136279171157106,-0.002806909644934279,-0.00019613170289591026,-4.2285028759633475e-05,6.104408816123925e-06,1.570108864068887e-06,-1.2544281050376881e-07],[-6.240845885842507e-07,-3.6583488626221074e-06,-2.1603884417485587e-05,-3.908501070774787e-05,-0.0007537291492256798,-0.0015860053423791419,-0.001281086184910583,0.01700698981099273,-0.0065149915517255805,-0.00013553861197519243,-0.0012220512815819427,0.00017466069918850916,-0.00015454285073392523,-0.0001029707664184858,-2.701610093056178e-06,-2.4552202284044048e-06,4.954235514614064e-07],[1.2601613426843075e-09,-3.2904057558355862e-06,-2.105066876745242e-06,-4.4912570676601176e-05,0.00012061121364091098,0.0018225903601168734,-0.002325346776125177,-0.00024118467809227035,-0.0009849704790420037,0.00047811078694689433,-0.000791160023308553,0.0007584195623979294,-0.00011580063541740757,-1.6976249850725028e-05,7.831952330180627e-06,4.382214485867646e-06,1.5290861832061695e-07],[5.278505683091891e-08,-1.408564708311843e-06,7.88978439638815e-06,-1.7508268312992053e-05,0.0003855911487929576,5.101219187950764e-06,0.00016653323059811703,0.00010026413669241675,-0.00010089594300267743,-0.0001292006697279755,7.591709045074928e-05,-0.0004889599151805426,-3.256409078229644e-05,-4.162089105622259e-05,2.3674685618896078e-06,1.6568155623666783e-06,2.2041977352828366e-07],[-6.451026926412585e-08,-2.8895315963997545e-07,2.7642476840391805e-05,3.777271816756313e-05,-4.4265309348767906e-05,4.736214880317167e-05,4.984664284154849e-05,-1.8288757811661552e-05,6.905630199732023e-05,1.800192987809354e-05,-3.3404516761068304e-05,3.193108127737349e-05,-1.9343645420028594e-05,6.710944433876179e-05,7.896767426137776e-06,1.7107055355798896e-06,8.925870848171887e-08],[-2.2923385252096896e-07,2.1603070954063966e-06,-1.1812493775191148e-05,-9.220588071267773e-06,-9.10852486112497e-06,-8.013077389932337e-06,-5.142526401874719e-06,6.279937257174559e-06,-7.5612790408338795e-06,-5.479658206216627e-06,-2.077304115856895e-05,7.765618974090828e-06,2.781103089054768e-05,-7.077631230613011e-06,-3.9139127964476296e-07,-1.7667166205373601e-06,6.185016577292004e-07],[3.2894449600917234e-07,1.4580833098621836e-06,1.2144238198687948e-06,-1.0453295506470434e-07,-1.4343658611136798e-06,4.600980876002648e-07,-7.982319214673503e-07,-2.0805049568026984e-06,-1.4392801948123208e-06,3.041934331175552e-06,6.48791672769744e-07,-2.1570461532606404e-06,-2.85620359079559e-06,3.420960728292533e-06,-6.0899533230731696e-06,-3.5981596892349215e-06,-7.68718382731264e-09],[-7.3628701187951e-07,-1.4574758262597072e-07,2.9376525736469693e-07,9.323689873686568e-08,2.7026452164585376e-07,-4.786193724543418e-07,5.649863325316285e-07,-1.828895798170542e-07,3.7278045610673615e-07,3.362243793047284e-07,-6.583880889315061e-08,-8.265796055004337e-08,-5.5633403516061135e-08,-9.782236680809145e-08,-1.0720386220545355e-07,-1.1074768441613658e-06,2.213904363729272e-07]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.1883280410851019,0.01401583919218429,-0.002961174388184524,0.0008627379009005456,-3.6055497298420115e-05,1.5207118012674448e-05,2.9903827830649857e-06,3.5844568665626356e-07],[8.189054476456589e-07,-4.216753616953681e-06,-1.1941546979349089e-05,3.586392266212526e-05,0.00013698131713790128,-0.0016386683909191669,0.006553638803644583,-0.064119299052506,-0.13769570975157128,-0.0015972509062757367,-0.0019918118678681107,0.0012122466096355416,0.00017910902506554537,-1.668507842372154e-05,-9.82580248541681e-06,1.1385248090169435e-06,5.609791264838577e-08],[2.0934255755695313e-07,-3.64678408961322e-07,-1.4936888478226284e-05,7.04353262196873e-05,9.384047926667865e-05,-0.0018820749641803188,-0.00011948105435357807,-0.002871572562604252,-0.009092056118786641,-0.00392963002485427,-0.0017775032600285921,-0.0007429210271422735,0.0006822828991726244,-1.1089661172774201e-05,-1.5243244431406686e-05,-3.418260014282926e-06,3.836710919610412e-07],[5.314498472044885e-07,-3.76226926394032e-07,-4.250104550195436e-06,-2.937096753982762e-05,-0.00016552145184287682,-0.00020705843308546027,-0.0017247782097624875,-5.885690197804118e-05,-0.0007482513425521424,-0.0004960820248371311,-0.0014751634966701723,-0.0014203256253756149,0.00013821729107696594,-1.870816710003361e-05,5.033365561785601e-06,-1.2783626089504081e-07,-1.631981728963772e-07],[-2.4899266110273305e-07,1.639873149533588e-06,3.4853936921027533e-06,6.549373879178046e-05,-0.00020139386605906782,-2.394585717081705e-05,0.00039896367190339003,-3.4608917882020586e-07,-3.606481346474412e-05,0.00011178017662066386,-0.0002121881249402543,9.188880836397283e-05,2.3237831172789857e-06,2.49418795891271e-05,-2.550230847656354e-06,5.620496618934996e-06,-1.9290672464416784e-07],[4.4154611093745536e-07,-3.0676860103280132e-06,-1.9321191475240943e-05,6.056286724072816e-05,-1.9408204846792833e-05,-0.00011466349306921024,6.057939851277293e-05,1.262377065677026e-05,7.151348796355925e-05,9.477030115596243e-05,-0.00011322784624398261,0.00012217453017217497,-0.00010085370523261317,-2.070604357791807e-06,-1.2742613276727962e-05,1.5104690337086468e-06,-7.944513448647443e-09],[-6.845231802849773e-07,8.891045832643126e-07,3.38940394484062e-06,8.06356870015202e-06,-1.3359432430094454e-05,-1.0772559590899808e-05,-6.1016346050726104e-06,4.963464078119215e-06,1.8537570623593687e-05,-4.751466517681511e-06,-2.5942202000997926e-05,2.8986421760401025e-05,4.013077533469079e-06,9.279650330165855e-06,-5.459542878222687e-06,2.3078570319411553e-06,-1.7901707583224563e-07],[-8.110121480071522e-08,5.311045634009822e-07,-2.5015701191301115e-06,-2.3247032383182464e-06,5.141841430997308e-06,1.0362518472727008e-06,5.714264364009176e-06,2.5755553615182767e-06,-1.7186179473889672e-06,-1.301839108216033e-06,-1.119526542242789e-06,1.7885807511441759e-06,-3.569704822455278e-06,-5.064759891162165e-07,4.4455051286668e-07,1.8553906292454458e-06,-9.146029410893117e-08],[-4.710051806292967e-07,5.967857812689856e-07,-6.707676460329476e-08,-2.1751067686713781e-07,3.743116568942459e-07,-7.190938089821281e-07,5.433226895136133e-07,6.463772131204513e-08,-2.793884635508901e-07,6.500610666675455e-07,2.940191632172905e-07,-6.033634799634081e-07,-7.812998288084096e-07,1.8932873071993194e-07,1.7658744674987728e-07,2.625264231067142e-07,-5.485599638357414e-07]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
