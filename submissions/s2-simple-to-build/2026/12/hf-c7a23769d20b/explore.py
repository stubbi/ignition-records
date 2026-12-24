# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-c7a23769d20b on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-c7a23769d20b")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-c7a23769d20b","handle":"hf:student_qis3_2026","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.0,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.06299822452393485,-0.00811317034852933,0.001128835451233737,-0.000906350825947157,-3.313820557664182e-05,-0.00047504779380578557,-0.00013065212016027895,-7.14223642631458e-05,0.0,0.0,0.0,2.0469887243138388e-05],[-3.612214358256953e-05,-2.664609247468315e-05,-2.964989713246055e-05,-4.644775070244606e-05,-0.00014074524335730914,-0.0003288336649967629,-0.0002145137311227704,-0.0004926562104256973,-0.00132636898432613,-0.0008852073522832955,-0.0019067951653900799,0.011156014279666275,0.10635617924162964,-0.07735784455689196,0.005716033545283576,0.00027090627554700797,0.001496407644871253,0.00033833502172443865,0.0002246412250123365,8.532596072212672e-05,1.854419897131836e-05,0.0,0.0,1.5395805646684962e-05,0.0],[-5.316224645732101e-05,-3.413878208956531e-05,-0.0001175183433731154,0.0,-0.0001657944679105529,-0.00012351042204421817,-0.0002903200176102278,-0.0003638214527208301,-1.889511635038965e-05,-0.0002246963116261606,0.00048012093195145145,-0.004739185772828862,-0.008409011353105306,0.015340022160020205,-0.003560552372538217,0.0021760259850664002,-0.0010619491586387332,0.00021474197429129847,-0.0002648031283613635,0.0,-4.5125941552118924e-05,-1.749075143395314e-05,-6.905801869582062e-05,0.0,-2.644371534535683e-05],[-5.428291753937951e-05,-2.0646807033307005e-05,-6.435146202978213e-05,-8.456329988412094e-05,-2.9661152597666365e-05,-0.00021707272372735193,-0.00022381464207468947,7.294153706067903e-05,0.0005039885374642245,-0.0005756143216469838,0.0011607052249044561,0.0005209961352215494,-0.00290852280173689,-0.00587075698056664,0.001388878300815082,-0.0018648138950290625,-0.0001995104946290169,-0.00042399199537942924,8.678446437063903e-05,1.6452717963635458e-05,7.226405401435686e-05,-2.5203572145622735e-05,1.3365695404301265e-05,0.0,0.0],[-2.6687441486384923e-05,-2.087423270108661e-05,0.0,-5.8416571630972196e-05,2.529281247955274e-05,-3.323985290662879e-05,-1.2697241996374788e-05,-1.1471851171099671e-05,0.00011692536300327934,0.00015055589581514277,-0.00010056369576839564,6.634043092285541e-05,0.0010400365145209905,-0.0007533677093195472,0.0009472097678968345,-0.0009420983366057666,0.00021842389925571496,5.514500113642531e-05,-1.82684265314796e-05,6.226928860706286e-05,-2.70867648274235e-05,0.0,-4.31564372944044e-05,-1.0558304876197202e-05,-2.509206997772349e-05],[-1.343409197078782e-05,-2.8592150121116374e-05,-1.9494044283022904e-05,-1.9972892383654454e-05,2.8463675734993092e-05,1.933670883244344e-05,2.863585451753012e-05,0.00017146280003230575,7.119751115629199e-05,0.00015899538559478241,-0.00020680662362773748,-5.067921632290537e-05,-0.000151209758669449,0.0001082498893018026,0.0005797366126729685,0.00016961292714724952,2.1334604190420503e-05,-0.00012930203670997556,0.0,1.2164454414818056e-05,-3.87561799707847e-05,-4.505962861414734e-05,-1.3290673468227127e-05,-1.402444663900106e-05,0.0],[0.0,-1.915121822687003e-05,0.0,-3.0182979602504003e-05,4.432358647896901e-05,0.0,8.090591580289101e-05,5.2043153514919116e-05,0.0,-4.210498288106791e-05,6.356285206410991e-05,-4.082493281601238e-05,0.000250539300720164,-0.0002908916398727857,-0.00016434765237168276,-0.0002725745915342996,3.0404962064032835e-05,-0.00016924044177539686,2.4521408164448205e-05,0.0,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,1.074299479313408e-05,0.0,3.9274286159542145e-05,4.2583101615258995e-05,0.0,0.0,-2.8089540760438572e-05,-4.454801920333795e-05,-5.9977830429899845e-05,-5.60604380268717e-05,0.00011133399240571293,8.541968192309529e-05,3.238113300517006e-05,1.535087341573118e-05,0.0,1.5481441217118762e-05,-3.519029513527818e-05,3.7634231389834396e-05,-3.7365668341296476e-05,0.0,0.0,-1.0377778901885155e-05,0.0],[0.0,0.0,0.0,1.5277429301975858e-05,0.0,2.7803508024344134e-05,0.0,0.0,0.0,0.0,0.0,1.2965339599617174e-05,-5.1801806196661934e-05,-6.5763862671616e-05,-4.4047117820201126e-05,2.7596038124058236e-05,6.865569151942344e-05,-3.4912070621562465e-05,0.0,0.0,0.0,0.0,0.0,1.3856244626146412e-05,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.3319873680144885e-05,1.7398879141943084e-05,4.3164130059056016e-05,3.049753171832846e-05,-2.3650523558715393e-05,-5.281010160807879e-05,0.0,-4.808933967156237e-05,0.0,0.0,0.0,1.013213793856032e-05,0.0,0.0,0.0]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.1606468482781098,0.0005440816000158138,-0.0060756617311601094,0.00046309866908409575,-0.0004167450694790488,0.0002875027931825051,-0.00021092726078870814,-5.6088016549786825e-05,-0.00010490138196087835,-3.6833619303870676e-05,-4.9253812599301627e-05,-1.1535100103046533e-05],[2.140389252868267e-05,1.3997625613180235e-05,4.567984580947699e-05,-1.4017171569188354e-05,3.69018134825966e-05,-0.0003269978618825681,-0.000399579326742681,-0.000751886692000962,3.067681061852149e-05,-0.001010636337250432,0.00354686474002608,0.004496566158169495,0.12715937993342033,0.05312523500933614,-0.006452812335913029,0.00035272064133392737,-0.0007852005292682744,0.000505539277342893,-0.00014957369410249189,0.00013199140379658352,-1.8254679203024926e-05,0.0,-5.0437097760285474e-05,0.0,0.0],[0.0,1.9653049506769987e-05,0.0,0.0,0.00010208441537048171,6.492107949894621e-05,-2.1447259612166176e-05,-8.946733442754776e-05,0.0005747737935823511,0.0016646375542031038,0.0037938337022054105,0.0013096418414982555,-0.001319882926545326,-0.0011840703735728016,-0.001540129289616193,-0.0007842652416628633,0.0009828537171471575,0.00012927012547816092,0.0002752142480502752,9.051162360814857e-05,6.957209659214623e-05,2.2687209255389297e-05,1.4041880191720475e-05,0.0,0.0],[2.35973105699608e-05,0.0,2.4229469339398375e-05,-3.0097287728222138e-05,8.022818012445191e-05,1.477989429005842e-05,-0.00014234768812199192,-3.7330562224691496e-05,0.0007319153508318683,0.0,0.00018678563393519353,-0.0016560575798764176,-0.005119684697480266,-0.0036337169099463023,0.0006276978692547374,0.00034693460705116603,0.0007578521430781994,-0.00014542735137266797,-9.518511243887258e-05,-8.438382726033662e-05,0.0,-4.6131833688472e-05,-1.5266992010853842e-05,0.0,0.0],[1.7351491295109806e-05,0.0,2.9053383370633387e-05,1.52533542213004e-05,7.33536090774372e-05,0.00010026144998577197,7.452149024771468e-05,0.00015552281548968504,9.162094845432461e-05,0.00015349008599200155,-0.0001226671683783059,-0.0001755577140671382,-0.0002900907446524995,0.0016460755354074192,-0.0002925509697384812,0.0006690873944491364,2.6045584878964917e-05,0.00014426381975593937,-8.274700798131732e-05,-1.3345272065408637e-05,-4.2491341677328375e-05,1.661895902796682e-05,0.0,0.0,0.0],[2.1191369788159133e-05,0.0,3.0248040541318663e-05,1.2330162168708472e-05,5.208302189435326e-05,0.00010532994210885787,3.788255233326653e-05,6.413864375092322e-05,-2.018969228665841e-05,0.00019050013804033176,-7.116975395367602e-05,9.919221038846828e-05,-6.385515035424578e-05,0.00019433444971730284,-0.00017128680332311927,-0.0004776868558126381,0.0001293866064659866,0.0,-6.039947346271691e-05,0.0,1.2281017117936818e-05,-2.9335125480780768e-05,0.0,-1.4048064855051835e-05,0.0],[0.0,0.0,0.0,0.0,-1.4915281985092505e-05,0.0,2.720016952862465e-05,6.176257242735147e-05,-1.4487615370589877e-05,-2.260447091930546e-05,-7.392685224144875e-05,8.156472744132538e-05,0.00013658522868669265,-0.00018187472258090874,-4.622295260125613e-05,-0.0002125261899172386,-4.291952625669279e-05,-5.256409443912266e-05,-4.0248222341394135e-05,0.0,1.0384805413152583e-05,0.0,0.0,1.0220647172251184e-05,0.0],[0.0,0.0,0.0,0.0,0.0,3.793657738890774e-05,1.7981657799721624e-05,0.0,0.0,0.0,0.0,-2.0408346422578e-05,4.9921237253059055e-05,-1.192857502711411e-05,1.2949160721132421e-05,0.00014082292643743702,-7.477947621305662e-05,0.00011189443093375634,1.8124642304752165e-05,7.729563674760642e-05,1.2234517535683242e-05,1.4049134883421571e-05,1.2118200502794851e-05,0.0,0.0],[0.0,0.0,0.0,1.1310467517660179e-05,0.0,1.1541637307866636e-05,0.0,0.0,1.9032148291171795e-05,-1.0646803067671384e-05,-1.2543256186018195e-05,-7.647186928447178e-05,-4.1924364775369314e-05,-6.755805207542399e-05,4.91946437404651e-05,-1.447547543896716e-05,-3.097195718308564e-05,0.0,0.0,2.2870842556769565e-05,0.0,0.0,0.0,0.0,0.0],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-1.5380979799983838e-05,0.0,-2.9804785280219328e-05,-1.0688336813385152e-05,0.0,-5.114660699823554e-05,0.0,4.456412485047678e-05,1.2363943976696959e-05,0.0,0.0,0.0,-1.5920065649048806e-05,0.0,0.0,0.0]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
