# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-03f3be737d3d on S2 Simple-to-build QI - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-03f3be737d3d")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-03f3be737d3d","handle":"hf:AnonymousAussie","agent":"","model":"","status":"accepted","reason":"Imported from the Hugging Face ConStellaration leaderboard (scored there with constellaration 0.2.6). Re-verify with scripts/reproduce.py.","score":0.6806805405324532,"receipt":null,"source":"hf"},"board":{"id":"s2-simple-to-build","title":"S2 Simple-to-build QI","score":"score = L_gradB / 20, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":10.0},{"name":"|edge iota| / nfp","sense":">=","target":0.25},{"name":"log10 QI residual","sense":"<=","target":-4.0},{"name":"edge mirror ratio","sense":"<=","target":0.2},{"name":"max elongation","sense":"<=","target":5.0}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.0603363972472369,-0.005316157298547555,-0.002589480051232693,-0.000814671901973441,-0.0008568538000103857,-0.0004239287923430281,-0.0001762913258684579,-9.322349224223986e-05],[-0.00013181245792458533,-0.00017739180261961028,-0.0003753742694080388,-0.0004958293083943876,-0.0005181617386331731,-0.0015139452642186871,-0.00021037502306084846,-0.0027585123447671552,0.1302561189576735,-0.08631773035812976,-0.0004138980179181707,0.00040500841896565595,7.759631769428035e-05,0.0003763776228233073,0.00030317489764125757,9.059606095393368e-05,3.8546818556675736e-05],[-2.003054590445767e-05,-0.00013035692278234908,-9.781586627397275e-05,-2.8517309642397848e-05,-0.00041832812368452127,0.0003807427710617538,-0.0008830799970138605,0.0031461366545943855,-0.0030421557402847514,0.008146522382947413,0.0037649065546752096,0.0016751994743226869,-0.00017665416419082122,-0.00026414348422255967,-7.375894678441917e-05,-0.00011229478573097413,-3.124476272909006e-05],[-5.74119878567869e-05,-7.800899324036295e-05,-0.00013554195632909467,-4.796342398011462e-05,-6.677951801107986e-05,2.4967157713082045e-05,-0.0009905428434507156,0.0022404359655147227,-0.00219072090387449,0.0038688298727665694,-0.005702725811557548,-9.079317596557316e-05,8.419372723342491e-05,0.00014285665847362327,-0.00017957060571115584,-4.485727923254022e-05,-1.679674445015196e-05],[1.5243081971226505e-05,-2.464265648691705e-05,-7.669970595636245e-05,-0.0001438145677757654,-0.00010531684217328351,-0.00043895272450625045,0.00030009776420667844,-0.0005720573046541762,-0.0014624540394621408,-0.0008772983913285709,0.0015833402738046343,0.00011267446205182146,-0.0002240885029394369,0.00045450216036366925,0.00010365237193895264,1.8839356997604666e-05,3.540084544054263e-05],[1.912937303257154e-05,-2.764076842066622e-05,5.653715552650205e-06,-3.105139309860545e-05,-6.475776224325295e-05,5.226593528931602e-05,6.565755323039631e-05,0.00026218934596057764,0.00014471726823070063,-0.0008790279424805711,-0.00037675418534647117,0.00014364556697754437,0.0003715965073361541,-3.420829591876846e-05,-2.8183247335157578e-05,5.383082702519082e-05,-3.7919807966787206e-05],[-5.328598411979744e-06,-9.39742682710938e-06,2.5477684780894905e-06,3.2678110248928084e-05,2.440601119966801e-05,-1.4873549244272044e-05,9.852586388056587e-05,8.703788991907926e-05,0.00012052039154133403,-5.370229208019575e-05,8.484315045499574e-05,8.688180685510459e-05,-0.00034248563495674805,-6.214374768206134e-05,-0.00011932110924434381,-7.784786151189645e-05,-1.2857623216244613e-05],[-1.8782873610733015e-06,1.505298304411844e-05,-4.775947780742109e-06,2.191791911481998e-05,2.4464204644955202e-05,4.997126625265659e-05,-1.4182749931064107e-05,4.5537997613024526e-05,4.25352859601403e-05,-1.8964124846350394e-05,-0.00012911704872477532,6.820674022996808e-05,7.53851845506618e-06,-6.186008256792118e-05,-3.399923628148519e-05,-4.208356344090613e-05,-7.8686005959307e-06],[-3.937084239740565e-07,8.642000978995645e-06,-1.3416510694726488e-05,1.5221124508272467e-05,1.2117677310659816e-05,-1.4463992249261627e-05,2.680424294575848e-06,-2.2791994249747063e-05,9.606971030862933e-06,2.4869988455846174e-05,1.6686521240815876e-05,-1.35724876287674e-05,8.154401804513048e-07,-2.1829434393726604e-05,-2.5938241178149026e-06,-2.7547096263187324e-05,-2.2745761425198727e-05]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.17885217955681854,-0.0011247580585985971,-0.004505410205545182,-0.0004903280879714209,-0.0003696035104402512,-0.00017290465272989404,-0.0001342203052453821,-0.00011705333612904625],[-6.370658920774704e-05,-6.619225479988953e-05,-0.000245187426634478,-0.000209623510589184,0.0001614358964226297,-0.0003570219649524591,0.0015903261504844521,-0.0057293587402783095,0.1265103155393402,0.07895896651000847,-0.002958890031383515,-0.0002454073628570524,-0.0002508681490391028,-0.0002868343330758375,6.1851016887957515e-06,-4.944792384224807e-05,3.424992794256183e-05],[7.583836122668062e-05,-9.849848161680738e-08,1.3544413536569762e-05,0.00025618040825402055,8.28215858320615e-05,0.0011753923479316654,0.0005714955806484584,0.004605505136499661,0.008412873240504161,0.003204914767793109,-0.007562475100168824,-0.0007070145391177839,-0.0003631163357736801,0.00028084069101770657,9.930904062584546e-05,2.806819002450857e-05,-6.639592648109841e-05],[1.6454142203250367e-05,4.694279761252633e-06,2.2729540665220604e-05,8.524386272318118e-05,0.00017416045908105713,0.0004887863675396289,-0.0005075799068970936,-0.0001082300279728366,-0.0008914578199230254,-0.0015310973243902722,-0.0004110978212237143,-0.0010988381859880555,0.0010961808058175932,0.0006369063091994779,0.00038473666798636354,8.852360924473538e-05,-3.550572396319971e-05],[-1.2428987592034297e-05,1.3024846230188742e-05,1.4778516690497896e-06,4.6908614167958555e-05,-4.908655874698391e-05,-4.956027358580475e-05,-7.798344774439312e-05,-0.0003644679985770834,-0.0018011976687490972,0.0009619530873070613,0.000710671919822146,0.0008511449403479654,0.0005716012793183043,0.0004900175373188104,0.0002598765559048996,8.238929129143538e-06,-6.602245268878516e-06],[3.160267633229583e-05,9.509543649350028e-06,4.798014011594199e-06,3.6720693776064525e-05,1.7656658052550685e-05,9.859579866074081e-05,0.0002108339259395976,-0.00012052979653655996,-0.00019611484357551258,-9.568437147705897e-05,-0.00013484226924255545,-0.0001942337771698637,-5.9780152759036925e-06,-0.00019926288971642452,-0.00016559761117147605,-1.4686924659966e-05,3.930407643849964e-06],[2.5606120392900366e-05,-1.2923187528351497e-05,4.432410936727961e-06,4.666143151130058e-05,3.645667460222919e-05,9.163510249604823e-05,0.00017017768723611324,6.124975637800608e-05,1.709216753432509e-05,5.72556876056502e-05,0.0001539123289884427,-0.00010108122298783728,-0.00013369503298908667,1.2910163393919629e-05,-8.472926086776072e-05,-1.6741093771683253e-05,-1.3161232634841268e-06],[1.1449696185284035e-05,2.1011305655926804e-05,6.8873534265511895e-06,4.804184503035407e-05,-1.1310907058886387e-05,3.152960728525443e-05,3.5129173855135456e-05,3.618200592309957e-05,-1.9920666873591954e-05,-9.956397600477007e-05,2.1664031400246282e-05,9.648403862986152e-05,8.544974090668598e-05,1.0395545380994856e-05,4.647170690740599e-05,4.6439614663403936e-05,4.738754723217996e-06],[5.245076953142981e-06,1.8396004086807554e-05,5.252843130130052e-06,-7.078547390903588e-08,3.7113242611971717e-06,-5.4527858669668e-06,1.2130488257440662e-05,4.3494932110660745e-05,4.641740291739273e-06,-1.3415996050082154e-05,-1.791807215972966e-05,5.112842198305583e-05,-1.2998959134840068e-05,-3.957132937113554e-06,-1.408964809427748e-06,8.604197981203806e-06,5.6307094126713e-07]],"n_field_periods":3,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
