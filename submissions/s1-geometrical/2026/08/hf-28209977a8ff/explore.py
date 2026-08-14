# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-28209977a8ff on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-28209977a8ff")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-28209977a8ff","handle":"hf:abraxas","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.9781532764907779,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.3418508069967291,-0.011056062916891228,0.0033051060220068897,0.00017317400033941497,-0.00017972018912991826,-0.0004783085640916469,9.885989004793197e-05,-7.937536771675759e-05],[-0.00012908107751789788,-0.0002675957213995732,-0.00024403320430100922,-0.00010760921190182716,-0.00029840942934768275,-0.0018643515227750114,-0.0001007901882540251,-0.06209450147900706,0.2481632784465844,0.0956654795082785,-0.038350467684044764,-0.0014239739449966725,0.004447995566212089,0.001115408445678754,-0.0006961806336508872,-0.0005843198755200294,0.0007806087757868926],[7.635093076962263e-05,0.00028581890103067056,-0.0006108360424032386,-0.0009151073096282063,0.0006266248903267976,-0.0013700688912035893,0.0133700079485395,-0.007418365214298455,0.01762037419163773,0.031124828949574926,0.006810741849965769,0.007754211977733145,-0.0007372862485433404,-0.0004334934187071556,0.00027853334689249457,0.0005357945959849578,-0.00014687020686724562],[-0.00067513551544842,0.00040219023572066035,-0.00045738845717349175,0.00043803427961008857,-0.0002666920454547036,0.001108747742535907,-0.0033756668963059633,0.0038577563586528244,-0.00032134623219504186,0.003111384049397482,-0.003841751251451252,0.0009682105412739756,-0.0007933430035235225,0.0011659265479938724,-0.0004917982759938638,0.00022057007210998425,-0.00012346356394072965],[-0.0006677221854146261,-0.00013526644568499576,0.0004242512661084773,-0.0003197843628128157,-0.00013739936478345267,0.0002680700645510788,-4.133151239156896e-05,0.00106191230898853,-0.0007866565708936914,-0.0008787293862554653,-0.00037152090993929635,0.0008318649169579694,-0.0007837453964668038,-0.0004000060394585994,-0.0005605447182245342,-0.000564366888509769,0.0003633788165576877],[0.0003415667736610787,-0.0005292883687485579,0.00041744586473485903,9.990236849295213e-05,0.0001780002525198449,-0.0002999780015515763,0.0004931204556239363,-0.000790878842136178,0.0011248285767552907,0.00027109572945257864,-0.00013664002077781414,0.0007578661117561953,0.00016763174312575067,-0.00042512919872591707,-0.00037190396790311587,0.00014110396627342754,0.0002622603007465639],[6.89635903053512e-05,4.83841352038935e-05,0.0004534793523024736,0.00013445826365435449,-0.00046549820373748343,-0.0006398196266351277,0.0009363114006673566,6.52538404418757e-05,-0.00019565886774830117,0.00011888354010292436,-0.00020818002098393483,0.0003669674475275032,0.00044797631348195876,-9.727723250024014e-05,-0.00011465630571740309,0.00015416363466226376,-5.179375194851871e-06],[-0.0001334842905387158,0.00045956938704082854,-0.0003027773047880318,-0.0010125918640644016,0.00043466098937722567,0.00035703687755344346,-0.0005050994646105083,-0.00016296011627070804,0.00019373762347565888,-0.00021393110081977107,-0.0003489197656477305,0.0002444109921056489,9.4653662577867e-05,5.7474747734559083e-05,-0.00026223467299991634,-0.00019898710829012987,-0.0005502193312223571],[-0.00026931383975275976,-0.00023357718223648697,-0.0001465263875238188,-7.851575067404326e-05,-0.0005902613951060694,0.0005429371239173319,-0.00022424691281597165,4.0503683412186334e-05,0.00019082482059586974,-0.00046873339361859615,-0.000368905375780807,-0.00014476603815433093,4.952714608593758e-05,-0.00011831475918321493,0.00023687934610909855,-6.378335199963712e-05,-3.977328278756236e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.3466673149957471,-0.01132000469150274,0.0013706865190586293,0.0004990908208929831,0.0021509666562538623,-1.7185575584295245e-05,-0.0005268251958357116,-0.000566233012500005],[-8.116982076422203e-05,-0.0001399849137932351,0.00032012365514023553,0.00012721174651315068,-0.001136459546250038,0.002891375902671885,-0.01741902590810741,-0.05862984786538569,0.2494686012402329,0.03692901559074658,0.041676461142790486,0.0011565026908144289,-0.0011756236245976015,0.0011665567696443721,-0.0002560770069295258,-0.00022446997850771293,-0.00033433377462220343],[4.1776594043993264e-05,-0.0007800613526263213,-9.826541001319592e-05,-0.0005612930196182458,0.0014885260890673754,0.000522065677589877,0.020286527747576204,-0.010483763220714487,0.02486735678560622,0.02551566789022598,0.029402126852694926,-0.004270962279510039,7.160272542942463e-05,0.0010295131166724134,0.0012820177125937287,-0.0004262183918660311,0.0002875295246489746],[-0.0003788887882358709,1.0532056073855852e-05,-0.0006181519499951535,0.0006765912383732276,2.2310665137412753e-05,-0.0005579600355818471,0.0027485464045718705,0.0029647826079801146,0.002484103976653787,-0.0007526717735607409,0.0028275729873140604,-0.004329911003726328,0.0006714054884738323,0.0002987946036195253,-0.00015332074282182345,-0.00036316827929748507,-9.730036642351086e-06],[3.420812350609632e-05,5.512296462361608e-05,2.9009899502373624e-05,-5.450613711957195e-05,3.9991116869926433e-07,0.0008522694593647546,0.000464613778461669,6.239544592399356e-05,0.0009562686733926349,0.00025234275125265385,-0.0003269266314049271,0.0005182108369446949,0.0005204584576351199,-0.0001362242728831845,-0.00017050220947627156,-0.0008042316645223343,0.0002215453533327059],[-0.0004206155247650807,-0.00010891402380310742,-0.0002831342985398066,-3.026244556163341e-05,0.0005798833882078002,-0.0003300939569736487,0.0007262336777814606,-0.00025665766271931923,-7.042991153083588e-05,0.0008547861046308519,-0.00032708445086806684,0.000610999096045519,-0.00024258877208331117,-4.797321534389733e-05,0.0001771708216447008,-0.00012872567795824366,0.00033225350059468194],[0.00011998838110318134,-0.0002986650134245896,-7.657315635183332e-05,0.00012227481393687852,0.00017538673405641687,-0.00021604318861446014,0.0003524842757465326,-0.0004559757588187206,-0.0004727095918651821,0.0008978984915089455,-0.0007043242893283498,0.0005493375554378849,-3.642748695992015e-05,0.00034446863233649345,-0.00013269473587384186,-2.422437687861314e-05,9.024874559612815e-05],[-0.00046329432340530037,0.0011669430745675665,-0.0001592367168221944,-0.0003793992618139166,0.00010739133919220484,-0.00024206049703154838,-0.0006880971283786542,0.00046467293959934,-0.000516342313200063,-0.00045097061993788464,-3.722556083211301e-05,0.0005310109645512561,-0.0003052152135788178,0.0002819993815736817,-3.782798168903117e-05,-2.9860418235585855e-05,-0.0004395964519362315],[3.663652930354209e-05,-0.0004945840645967446,0.0003388527778375949,-0.00015752257653678527,0.0002562503779328063,6.512800798581304e-05,0.0001724698677690002,-0.000296814965791438,0.0005058919275909242,0.00032304771360503696,-2.510328768980586e-05,-0.00016362483072593074,6.032657605580979e-05,-0.00012711286381848058,3.031647134294448e-05,-2.202091137313579e-05,-9.335790152367252e-05]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
