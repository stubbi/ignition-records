# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-3cab3b75a1d9 on S3 MHD-stable QI (multi-objective) - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-3cab3b75a1d9")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-3cab3b75a1d9","handle":"hf:phanerozoic","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":151.227092110504,"receipt":null,"source":"hf"},"board":{"id":"s3-mhd-stable","title":"S3 MHD-stable QI (multi-objective)","score":"HF score = hypervolume of feasible set, ref point (1, 20). Arena credit = MARGINAL hypervolume added to the community front.","tolerance":0.01,"constraints":[{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-3.5},{"name":"edge mirror ratio","sense":"<=","target":0.25},{"name":"flux compression in bad curvature","sense":"<=","target":0.9},{"name":"vacuum well","sense":">=","target":0.0}]},"boundaries":null,"results":[],"front":[[-12.745864715306357,13.188509890714046],[-12.717054571284116,13.153186672152856],[-12.69339672931922,13.08395549706978],[-12.652635739627435,13.06230647875495],[-12.644740394883012,13.010900374410852],[-12.643207115224008,12.984388750258242],[-12.604927495194,12.948258475123373],[-12.593829126360124,12.827907873689067],[-12.534584142550578,12.792580473151386],[-12.50846883981055,12.78954853019717],[-12.501510574878054,12.722621447608093],[-12.46615348665434,12.711745053268466],[-12.43620219319915,12.667479359483092],[-12.399035799186265,12.663043414113831],[-12.365226148322229,12.633430093859573],[-12.288543748693245,12.627869715623813],[-12.27700558544172,12.586757019957199],[-12.274227323551443,12.583940443600506],[-12.258052098938439,12.561950078902743],[-12.186215769053899,12.49332518792218],[-12.141672619213477,12.49170546703429],[-12.1278214826486,12.488785437186174],[-12.126042524449002,12.480296927800106],[-12.119746166731304,12.448165249224106],[-12.113664000478735,12.364034416581687],[-12.029355464023206,12.356420248751881],[-12.027645818386858,12.347132080367517],[-12.022089354737652,12.330418658045401],[-11.993844116855369,12.328666535374827],[-11.989996599733646,12.252753388992147],[-11.954013454471257,12.223175084794015],[-11.927705336073597,12.188335091555341],[-11.919121651341618,12.146384939188323],[-11.881539824201079,12.104315512311304],[-11.771784231550484,12.075087302130195],[-11.752170632989753,12.007106368329035],[-11.743657869494637,11.988522829609856],[-11.712170730328832,11.983773482052632],[-11.706086717155095,11.966124469322628],[-11.689658575688515,11.957727163341854],[-11.682168058678165,11.890693642167328],[-11.671344820148496,11.865689063328848],[-11.668814430367782,11.791837976760041],[-11.6103677940559,11.65865057641118],[-11.606526782854237,11.58862207060747],[-11.540192529055073,11.552425700249998],[-11.522934142723415,11.507937490823018],[-11.455407924512805,11.500788170964174],[-11.444336060358339,11.493556801309186],[-11.40572568526273,11.43047650124416],[-11.334420688618064,11.415426010443115],[-11.32946799666119,11.413247887681955],[-11.31415018180238,11.383861587376423],[-11.28634102080852,11.36268936781841],[-11.283842563661032,11.336128229043979],[-11.235144275011237,11.335164676863107],[-11.213526731276941,11.285371308484871],[-11.143992049424815,11.284686757948693],[-11.112582088982705,11.273317383344791],[-11.10820186909147,11.245003898101034],[-11.062973921324927,11.119376296580747],[-10.86538823002926,11.11326094247429],[-10.800224872231441,11.035926228399584],[-10.615717935820589,11.00436737339741],[-10.596611416389848,10.9787213783855],[-10.574791611563993,10.962961447294553],[-10.544849067675104,10.959174750095249],[-10.512102576749534,10.954018854397416],[-10.494382511185947,10.943067782626521],[-10.447903584912524,10.92774583638935],[-10.378373056681212,10.89687231759158],[-10.249101169942286,10.888199751765505],[-10.246533562883254,10.882125593038875],[-10.235054650503772,10.86338606955023],[-10.191182375851582,10.862604680262537],[-10.186291258584271,10.861492399807897],[-10.155296093954066,10.860500147793203],[-10.135278084229308,10.856669265981443],[-10.127464908896105,10.852621717565924],[-10.12652523510809,10.82783477222585],[-10.105497172551521,10.807723702499501],[-10.102730634134794,10.795584078196033],[-9.96226777585219,10.709943366262134],[-9.910176817050367,10.696179150452501],[-9.904582146622971,10.694145541557923],[-9.857346409916843,10.631384209524208],[-9.751496087557122,10.567687693782648],[-9.743425260079869,10.539000750521897],[-9.720456283961894,10.511839749946576],[-9.675723281626045,10.510893380940402],[-9.6435064936109,10.424434361866323],[-9.602520086127026,10.40464742991883],[-9.550943928635567,10.400479062528555],[-9.488473018875453,10.380399918223214],[-9.430280987413475,10.369436977012157],[-9.419487202685676,10.365714671489048],[-9.406255108953822,10.345401862501975],[-9.396994177174358,10.342356433897605],[-9.393760006290334,10.324107958894464],[-9.369937125152473,10.307909025498063],[-9.324156383603704,10.298056573919524],[-9.32410275697461,10.280571690285086],[-9.267314431097626,10.26911297662305],[-9.245990817724453,10.260477742804195],[-9.228027138516751,10.251964466861578],[-9.227591248369803,10.24188934152664],[-9.210498463698434,10.215011912455028],[-9.204831061908676,10.168653301975093],[-9.190448576051779,10.156099289799341],[-9.11662687737833,10.091961814034347],[-9.008883714035065,10.051460412630368],[-8.924050517834413,10.043855793488667],[-8.909291927815588,10.03320907548555],[-8.904255080740374,10.013499822367576],[-8.898802152403988,10.010874530099203],[-8.865693218282107,10.01066932464871],[-8.865588192756082,9.981494626461199],[-8.845682494973396,9.967623262943755],[-8.836696277371212,9.964408627291116],[-8.756633725104487,9.921420840319477],[-8.57716194732775,9.91467172855686],[-8.574846346138319,9.875748616623754],[-8.512337752835457,9.866937391039427],[-8.506207790133242,9.86658482569038],[-8.489608454785635,9.84321618032204],[-8.47511846000712,9.833748575981451],[-8.4672441692074,9.808691422387358],[-8.414861349666051,9.802857483240837],[-8.357174208251253,9.758115942579712],[-8.325363710126059,9.719302129645387],[-8.318160129714293,9.716504808926102],[-8.303765857327615,9.700186974440212],[-6.0972303270180594,8.28331197009015],[-6.043011833404837,8.236651151082553],[-6.035094448410145,8.197494682795172],[-6.005183174272277,8.193460149112072],[-5.998359916841393,8.142090472487597],[-5.966428587065567,8.129316949751686],[-5.95764444433556,8.048073383579734],[-5.882514209406306,8.042395800752592],[-5.858460034956051,7.998521039769609],[-5.834180750038776,7.985262327566026],[-5.797010066258801,7.962629222242166],[-5.787729579412286,7.936717392953571],[-5.7058354248129675,7.932574927994259],[-5.699148702616081,7.930193585791856],[-5.680750973490138,7.925698638250386],[-5.680032570112612,7.924778652554821],[-5.666364312535243,7.91138175346864],[-5.648198514007194,7.9098773894275665],[-5.642874868082255,7.897457826633902],[-5.639367832435729,7.875924161041118],[-5.349090098443153,7.839090057464852],[-5.243045488262181,7.561635821979782],[-5.190570201387626,7.558619217385945],[-5.188743299990848,7.550611276549455],[-5.182559818953157,7.548927459255129],[-5.181499023834763,7.527844291824466],[-5.171719099295762,7.50424522832228],[-5.160592200946425,7.499347397561889],[-5.1584259252870455,7.497257659006682],[-5.151711100272085,7.494200878612165],[-5.149852680923124,7.475865277563491],[-5.13905893998254,7.433077614839063],[-5.107247822450566,7.409872096202405],[-5.0938948826868575,7.408429965989277],[-5.092909140751075,7.403985527170784],[-5.080890740841402,7.400927164222275],[-5.075709254508351,7.376261718707527]]}')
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
