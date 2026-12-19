# /// script
# requires-python = ">=3.10"
# dependencies = ["marimo", "numpy", "matplotlib"]
# ///
"""Ignition submission hf-f68cf8766b93 on S1 Geometrical - generated explorer notebook."""

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", app_title="Ignition hf-f68cf8766b93")


@app.cell
def _():
    import json

    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return json, mo, np, plt


@app.cell(hide_code=True)
def _(json, mo):
    DATA = json.loads('{"submission":{"id":"hf-f68cf8766b93","handle":"hf:alexanderrrrrrr","agent":"","model":"","status":"accepted","reason":"Scored by the ConStellaration leaderboard on Hugging Face, which did not record the constellaration version it used. Ignition has not re-run it yet: python -m harness.cs reproduce re-runs it locally.","score":0.9856898067498455,"receipt":null,"source":"hf"},"board":{"id":"s1-geometrical","title":"S1 Geometrical","score":"score = 1 - (max_elongation - 1) / 9, clipped to [0, 1]; 0 if infeasible","tolerance":0.01,"constraints":[{"name":"aspect ratio","sense":"<=","target":4.0},{"name":"average triangularity","sense":"<=","target":-0.5},{"name":"|edge iota| / nfp","sense":">=","target":0.3}]},"boundaries":[{"r_cos":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,1.0,0.3190966314068272,0.018105217274586444,-0.0046260158821555845,-0.005400550248979917,-0.00026149660478315135,-0.0011717209423197186,-6.589612436721249e-05],[-0.00019064144685094884,0.00040282239022243737,0.0009713945092377992,0.003431761709421992,-0.0011576540246372238,-0.0589865920221087,0.006284641055389065,0.25467422688181307,-0.018167393126369304,-0.002989733488628194,0.0016460698447734207,0.001057786258368801,-0.0016148830982712175,-0.00025531579781631864,-0.00019406947742053006],[9.828771702387597e-05,-0.0004937099904601109,-0.0018420823889250249,-0.0012163726062997115,0.019325325256353797,-0.005761622670659913,-0.012652689862146389,0.021809508999272146,0.000683781674066995,0.0024414137641204157,-0.0012079969814054647,0.0007289969402745164,-0.0007462515182943994,0.00036832190128762224,-0.0004809209293415395],[0.0005061451719346699,-0.0002854269095494294,0.0016382777566606647,-0.008920164320566939,0.004813250600257622,0.0034580517291693236,-0.0007385438542274594,0.0001418477571263416,0.0010824959187604405,-0.0007976849686174178,0.0012654068257943348,-0.0010539334052682837,0.0009928615125464927,-0.0010399040507264826,-0.0003846597935692941],[-0.0006000352287041889,0.00023774893692657802,0.0039056527782025843,-0.001792568361853597,-0.0003462115344200263,0.0016059538013478958,0.00048013926191324075,0.00030633355878132275,0.0008746827451687937,0.0003648892742859083,0.0006755751141148773,0.0008150693492417477,-3.9288257676149997e-05,0.0001397294205912133,3.6822975214932714e-05],[0.000432656483008265,0.00011435927022586467,0.0019354240680331816,0.0003160959812585502,-0.0005992706798197959,0.0008081009247359518,-0.00011940498076547644,0.0008905534775146464,-0.0001914645042302044,0.0004836815298834787,0.00010104227161633408,0.0004465178669189373,6.007990056857105e-05,0.00043722586031597386,5.832954804703691e-05],[0.0011900167572981132,-0.0016400456964844616,0.0005435435477633054,-0.0002626432563212737,-0.0006940363794860767,-5.444398826717738e-05,-0.0006606966482807617,-3.53407961523583e-05,-0.0006815167876839514,-1.740892606531289e-05,-0.0007189828825955091,-1.5856696910639964e-05,-0.0007014894030429261,0.00022555710916963165,-0.00021930034515501136],[0.00037413567565817464,-0.0018864525401263356,0.00012872923644582446,-0.00038726500136259485,-0.00024131464749969095,-0.0003863813874317553,-0.00023765202517332242,-0.0003754804437101439,-0.00024043793312047157,-0.0003763729329142153,-0.00020150627444822492,-0.00038064632820231033,-0.00030614439772052,-0.0003313164764034025,-5.8800395873658926e-05],[9.995398024893943e-05,-0.0006467626456656473,0.0002639901601576928,-0.00013675250613165394,0.00023027851654712343,-0.00014793082162577523,0.0002183557726206893,-0.0001455545108153504,0.00021673634202687273,-0.00016120582743056372,0.00018869418687382337,-0.000102004236165879,0.0001370160888091266,-0.00011519368935292687,6.932550755690209e-06],[0.00018125644651317908,-8.566862705805761e-05,0.0002291831622201936,-2.0110363752402066e-05,0.00022985990386860866,-1.662594394378441e-05,0.00022712496593335182,-2.2447360763607617e-05,0.00023109970743064064,-9.03331834605116e-06,0.00020965723652658112,-4.15813376902425e-06,0.0002123789377832274,3.1152805005483696e-06,4.666314139139603e-05],[7.697213526937446e-05,1.1026015715479754e-05,5.9881979496483256e-05,5.4239218975646576e-06,5.0781666274439416e-05,9.006866433315075e-06,5.152920142489359e-05,1.3974602509892701e-05,3.668189058876681e-05,3.1985537110700005e-05,3.586574616386608e-05,2.8302272669760913e-05,3.6478364608011235e-05,5.003633513930982e-05,2.1825468525766417e-05],[-1.5655887782523296e-05,-1.4905947041614957e-05,-2.1074383607718255e-05,-5.076220787047013e-06,-2.03857716566382e-05,-2.8879297754140767e-06,-2.3451612882289735e-05,7.698040830809879e-06,-3.005451183896537e-05,1.0683142214360797e-05,-2.9229266568745977e-05,1.061511321103218e-05,-2.9717477855157157e-05,3.85862871610931e-05,-7.711377237964292e-06],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,1e-12,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"z_sin":[[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,-0.3096765817385593,-0.03171400881166397,0.0005847093256731193,0.0029920781970849564,0.0006494979161449972,-0.00041806913957028314,-0.00018260075906725701],[-0.00036565649137543097,0.0009405782811152153,0.0008851104529686625,0.0030260450132548068,-0.005884306472823632,-0.054782605231087,0.029824975424249184,-0.2554060551591402,0.005220789575256825,0.004873494978258003,-0.003360768980839029,-1.732265645840501e-05,-0.0010812515735811616,0.0005045647502125521,-0.0005409150041196614],[-4.73466605071754e-05,-0.002103694834538257,-0.0015291514480956236,-0.0016485458900124819,0.018908591201827918,-0.01321235643075301,0.013412743590697601,-0.02291891642307361,-0.0005649764212294383,-0.004543336827589239,-0.00018755420492361458,-0.0023700708530018585,-0.0008908307869328952,-0.0019121958959274822,-0.0004950264417566829],[0.0005010559692833018,0.0006138347170611086,-0.0009047428093212727,-0.00831696969862235,0.005286527704837066,-0.005315045162451688,0.0006602287991530688,-0.0015225218046493083,0.00011802114623082258,-0.0011337845143535555,-0.00017282914790622546,-0.0014846765296452327,0.00010263584954085053,-0.0010249986600076254,0.0004064451490290315],[-0.0006469749034704518,0.000796646416344151,0.0031879074560104384,-0.0026203938366609874,0.001703346655532935,-0.00026169402986835527,-0.00029876197250903373,8.54335533089616e-05,0.0002954718479178972,4.855758946882651e-05,0.0002863238766991659,-0.00011044099771274056,0.0006962866699031834,-0.0003514230738937908,0.0008720024681453006],[0.0008308708060992484,-0.001695960262935948,0.0010081540455401184,-0.0002548393765934943,6.870458018745187e-05,-4.195832177381576e-06,0.00013445711144986514,0.00030349987260337664,0.00019537503444810354,5.6866177687902004e-05,0.00021290379432905112,0.00013987909849351988,0.0002711480388168194,0.0004830954892035371,0.0002218908389422832],[0.000961496817921821,0.0005536631987530842,-0.0004064501750099621,0.00045147504067298636,0.00027093947396650443,0.0003129973544139205,0.00025690847562288675,0.0003078775823034952,0.00027195161798802283,0.0003133932243021923,0.0002693636540522284,0.0003152739985708024,0.00012942413107641505,0.00025882024833505125,-0.0001506214113203212],[9.984703685215885e-05,0.001463819312152827,-0.00044184965181573313,0.00028928971145238824,-0.0001423073786201042,0.0002586693004999637,-0.00014602685141039604,0.00022900278137005212,-0.00014245595934069422,0.00022282761630069032,-0.00013663182405576965,0.00021702534948014402,-6.24263714754551e-05,7.709063755873311e-05,-0.00020363328242439737],[-5.9534357609769525e-05,0.0005225911241833457,-0.00034035742780009484,4.385878365091144e-05,-0.00029104781544053054,4.221495871724303e-05,-0.0002732019878290463,2.8636775574111876e-05,-0.00027883799416239513,7.5069871647500814e-06,-0.00026383240857704663,-1.646916364893052e-05,-0.00017885652202085343,-5.6735454040514975e-05,-6.121443147211958e-05],[-2.5208741096006177e-05,8.203277980175826e-05,-7.194552095015086e-05,-8.448977875791994e-07,-6.631992140760687e-05,-1.4312026302307652e-05,-6.0525413749943494e-05,-1.1602611686423508e-05,-4.6244393633100887e-05,-2.2851574545266057e-05,-4.039968705997105e-05,-6.0761269121630806e-05,4.891294831165964e-06,-9.033422111578389e-05,8.881309619507852e-05],[3.8053938059106415e-05,5.049138201760579e-06,6.589626102076279e-05,8.140299796407748e-06,8.102929784348695e-05,1.3780634767470395e-05,7.924144358045203e-05,1.1249109141923225e-05,8.118173630444162e-05,1.9169264380369274e-05,0.00010687698808879739,-1.6589790185012966e-05,0.00011391571267124133,-5.559733613705512e-06,9.72266045707993e-05],[3.443839828672602e-05,-2.3752717856730516e-05,4.750120651128046e-05,-3.121559590344089e-05,4.313817226569465e-05,-2.7428659720197307e-05,4.49322684279998e-05,-2.3870397747711964e-05,4.1579879988427934e-05,-3.45303404954397e-05,6.0945840846288e-05,-2.785250030393726e-05,3.4856452874688156e-05,-8.770635066952003e-06,9.496804764399834e-06],[0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0,0.0]],"n_field_periods":4,"is_stellarator_symmetric":true}],"results":[],"front":null}')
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
