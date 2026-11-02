# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-0bdcd44a0e82 on S3 MHD-stable QI (multi-objective) - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-0bdcd44a0e82")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-0bdcd44a0e82","handle":"hf:MehmetAkifOltulu","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":283.3647811070397,"receipt":null,"source":"hf"},"board":{"id":"s3-mhd-stable","title":"S3 MHD-stable QI (multi-objective)","score":"HF score = hypervolume of feasible set, ref point (1, 20). Arena credit = MARGINAL hypervolume added to the community front.","tolerance":0.01,"constraints":[{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-3.5},{"name":"edge mirror ratio","sense":"<=","target":0.25},{"name":"flux compression in bad curvature","sense":"<=","target":0.9},{"name":"vacuum well","sense":">=","target":0.0}]},"boundaries":null,"results":[],"front":[[-32.44913151514187,19.86375129992165],[-32.181687251153214,19.75521788804767],[-32.0394985999997,19.662220102354016],[-31.779704370702444,19.524811155319565],[-31.64978701493396,19.44691699310844],[-31.502249190187104,19.349316791917506],[-31.230959919071775,19.226415844929683],[-31.01535034676233,19.106269814004484],[-30.776762640303758,19.0184919886773],[-30.654255556711558,18.93310617425779],[-30.41453335349211,18.806389550350477],[-30.24329346781542,18.72241296869854],[-30.097291461873873,18.634844557415953],[-29.9222699897748,18.54793416067524],[-29.78359553161744,18.461676625102562],[-29.635677420838004,18.376066796672927],[-29.488746349508535,18.29109952299976],[-29.28171162281983,18.198520065426706],[-29.110091809600846,18.1038087971281],[-28.998279945643414,18.02495952543794],[-28.759037740211816,17.912718787537678],[-28.573599632975203,17.822562933597638],[-28.466648682241676,17.75133271351775],[-28.174425176211187,17.61348551800828],[-27.916060402926107,17.492461636747265],[-27.798171797403743,17.41972003349989],[-27.641411653287904,17.31584485054342],[-27.407524707423626,17.160566094462418],[-27.15749140953651,17.083571896434233],[-27.026613292413767,17.008295643741548],[-26.7666117691109,16.884256746326848],[-26.538333060326625,16.769346307746883],[-26.310646562640297,16.64839152629705],[-26.15114454389382,16.53208420702389],[-26.038379743192593,16.449911450719252],[-25.88306486319729,16.34872957094833],[-25.605433158920494,16.218221642540797],[-25.306086786710633,16.09374409532638],[-25.148683027220713,16.03266274232734],[-24.97924243291591,15.938062741804746],[-24.628255991444835,15.789019832630332],[-24.46025889261028,15.678747649374573],[-24.12830152902304,15.574252920312944],[-24.04980474072598,15.51716631329814],[-23.95364868941958,15.447346014054729],[-23.525394122319344,15.306078638112838],[-23.32671171793375,15.168797676363564],[-23.067202939465023,15.066597006677558],[-22.877906600302985,14.962098462355204],[-22.707931155399166,14.85764473873696],[-22.576277504321478,14.784013591863904],[-22.231222226965006,14.659498293011602],[-22.109535314649452,14.579016133601774],[-21.86396067604691,14.41960767767789],[-21.600382326898124,14.29885518495686],[-21.388796068483064,14.164544501281748],[-21.1847485883869,14.067042591283593],[-21.047510400532545,13.980085397464393],[-20.81106984954536,13.835267045569369],[-20.54963922819615,13.720660860033142],[-20.443207369776516,13.662873998224583],[-20.205904898869882,13.560768333047863],[-20.009122722527074,13.455977434320797],[-19.83759937234477,13.396245146176327],[-19.485933252004994,13.26677363848527],[-18.73814282102235,13.172363357662974],[-18.54923555869316,13.057393504939773],[-18.430219870861656,12.993118971607485],[-18.261270352207895,12.888947925120316],[-18.138305222364366,12.81879417669527],[-17.982203276455387,12.739337705099958],[-17.844817643361715,12.639004080414008],[-17.618865427795498,12.525173920080901],[-17.46316768823346,12.436855666555548],[-17.322182068667615,12.34395238804772],[-17.06754511648709,12.203507812513019],[-16.92950254040629,12.112333205033112],[-16.80819378608003,12.039939306994212],[-16.575050999092156,11.8955100969156],[-16.380803018347933,11.7819443649196],[-16.233796765795738,11.681550639594297],[-16.017274504527727,11.576856319555517],[-15.877341202606125,11.476457466344357],[-15.656796161163424,11.363293295987244],[-15.539203049413414,11.278363384929191],[-15.372754073704888,11.187327956351998],[-15.234674572136047,11.086917731075426],[-14.920059161241237,10.957484981916917],[-14.784782730257554,10.857089509125357],[-14.562007822585366,10.711378314707357],[-14.285913884848037,10.571988088271903],[-14.051698456753037,10.494182152920127],[-13.877035258715113,10.38689723386796],[-13.650484553888354,10.224499218713706],[-13.565672739435232,10.16317954478295],[-13.377514503232812,10.0300956970805],[-13.246957518539084,10.009643319301992],[-13.154170178920495,9.855880958985281],[-12.9606989304635,9.723861405174796],[-12.741667255678907,9.594421971915072],[-12.542920568253393,9.466689240346707],[-12.348316853036794,9.341453614088303],[-12.168425307849244,9.223714997004858],[-11.967844459871667,9.090266942313704],[-11.8243351776051,9.039660001558127],[-11.771981498396853,8.968206911177395],[-11.589838978587835,8.8349167743644],[-11.357226098624048,8.689413167253074],[-11.1093349965116,8.539300840267705],[-10.894751848649097,8.391551101343856],[-10.674134167475184,8.247499167299967],[-10.39961968586774,8.065044116783605],[-10.262088722872424,8.040016606489111],[-10.212004214903958,7.977255527155552],[-9.96687406855246,7.854806511564953],[-9.854992630540602,7.779793348698666],[-9.720764276312694,7.6791939279763115],[-9.627564131300666,7.620865392493654],[-9.47298673638852,7.607332824475663],[-9.436085521105625,7.506989573694008],[-9.268827503397192,7.39601096801544],[-9.19529529026794,7.340625523367346],[-8.92251045074707,7.209186785618851],[-8.656712845852303,7.040078143948555],[-8.509853094334101,7.014845517639892],[-8.480321223221255,6.960951210131348],[-8.267003939252213,6.833800880194676],[-8.09116259042851,6.676569465300264],[-7.854993915949956,6.573152249784507],[-7.463366170100449,6.47860590547729],[-7.325622564553479,6.430774861926234],[-7.1116028698838445,6.33701917917027],[-6.920885988118857,6.200978564972953],[-6.775016967547261,6.039916909084363],[-5.281252887522851,5.911888551056845],[-5.077917067813113,5.899908742178451],[-5.034543624881968,5.849581110375291],[-5.025796812090126,5.839515584014671]]}')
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
