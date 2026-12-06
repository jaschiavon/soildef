"""
Reimplementacao do metodo Aoki-Lopes (1975) - SOILDEF 3.0 (P.C. Aoki & N. Aoki, 1989)
Unidades: cm, kgf, kgf/cm2.
Arquivos: OBRA.DAT, SOLO.DAT, CARGA.DAT, PONTOS.DAT -> RESULTS.DAT
"""
import math, sys
import numpy as np


def read_lines(path):
    with open(path, encoding="latin-1") as f:
        return [l.strip() for l in f.read().replace("\r", "").split("\n")]


class Reader:
    def __init__(self, path):
        self.l = read_lines(path); self.i = 0
    def raw(self):
        # linhas em branco (diagramas nao usados no formato do BASIC) sao ignoradas
        while self.i < len(self.l) and self.l[self.i] == "":
            self.i += 1
        v = self.l[self.i]; self.i += 1; return v
    def num(self):
        return float(self.raw())
    def txt(self):
        return self.raw().strip('"')


def read_solo(path):
    r = Reader(path)
    nperf = int(r.num()); nmax = int(r.num())
    perfis = []
    for _ in range(nperf):
        n = int(r.num())
        perfis.append([(r.num(), r.num(), r.num()) for _ in range(n)])  # (z_base, E, nu)
    return perfis


def read_carga(path):
    r = Reader(path)
    nel = int(r.num()); ndmax = int(r.num())
    els = []
    for _ in range(nel):
        t = r.txt().upper()
        if t == "C":
            e = dict(tipo="C", x=r.num(), y=r.num(), rs=r.num(), rb=r.num(), L=r.num(),
                     PB=r.num(), n1p=int(r.num()), n2p=int(r.num()), n1l=int(r.num()), n3l=int(r.num()))
        else:
            e = dict(tipo="P", x=r.num(), y=r.num(), sl=r.num(), sb=r.num(), L=r.num(),
                     PB=r.num(), n1p=int(r.num()), n2p=int(r.num()), n1l=int(r.num()),
                     n2l=int(r.num()), n3l=int(r.num()), ang=r.num())
        nd = int(r.num())
        diags = []
        for k in range(nd):
            diags.append((r.num(), r.num(), r.num(), r.num()))
        e["diags"] = diags
        els.append(e)
    return els


def read_pontos(path):
    r = Reader(path)
    n = int(r.num())
    return [(r.num(), r.num(), r.num(), int(r.num())) for _ in range(n)]


# ---------------------------------------------------------------- discretizacao
def discretize(e, base_mode="equal_dr"):
    """Retorna duas listas de cargas pontuais (x, y, c, P): base e atrito."""
    base, fric = [], []
    if e["tipo"] == "C":
        R, n1, n2 = e["rb"], e["n1p"], e["n2p"]
        if e["PB"] != 0:
            q = e["PB"] / (math.pi * R * R)
            for j in range(n2):
                if base_mode == "equal_dr":
                    r1, r2 = R * j / n2, R * (j + 1) / n2
                else:  # aneis de areas iguais
                    r1, r2 = R * math.sqrt(j / n2), R * math.sqrt((j + 1) / n2)
                A = math.pi * (r2**2 - r1**2) / n1
                rc = (r1 + r2) / 2
                for i in range(n1):
                    th = 2 * math.pi * (i + 0.5) / n1
                    base.append((e["x"] + rc * math.cos(th), e["y"] + rc * math.sin(th), e["L"], q * A))
        rs, n1l, n3l = e["rs"], e["n1l"], e["n3l"]
        for (d1, d2, f1, f2) in e["diags"]:
            h = (d2 - d1) / n3l
            for k in range(n3l):
                za, zb = d1 + k * h, d1 + (k + 1) * h
                fa = f1 + (f2 - f1) * (za - d1) / (d2 - d1)
                fb = f1 + (f2 - f1) * (zb - d1) / (d2 - d1)
                F = (fa + fb) / 2 * h
                zc = (za + zb) / 2
                for i in range(n1l):
                    th = 2 * math.pi * (i + 0.5) / n1l
                    fric.append((e["x"] + rs * math.cos(th), e["y"] + rs * math.sin(th), zc, F / n1l))
    else:
        # elemento prismatico: canto (x,y), lados L (angulo ang com OX) e B
        a = math.radians(e["ang"]); ux, uy = math.cos(a), math.sin(a); vx, vy = -uy, ux
        SL, SB, n1, n2 = e["sl"], e["sb"], e["n1p"], e["n2p"]
        if e["PB"] != 0:
            P = e["PB"] / (n1 * n2)
            for i in range(n1):
                for j in range(n2):
                    s, t = SL * (i + .5) / n1, SB * (j + .5) / n2
                    base.append((e["x"] + s * ux + t * vx, e["y"] + s * uy + t * vy, e["L"], P))
        per = 2 * (SL + SB)
        pts = []  # pontos no perimetro, peso proporcional ao comprimento
        for (n, L0, p0, d) in [(e["n1l"], SL, (0, 0), (ux, uy)), (e["n2l"], SB, (SL * ux, SL * uy), (vx, vy)),
                               (e["n1l"], SL, (SL * ux + SB * vx, SL * uy + SB * vy), (-ux, -uy)),
                               (e["n2l"], SB, (SB * vx, SB * vy), (-vx, -vy))]:
            for i in range(n):
                s = L0 * (i + .5) / n
                pts.append((e["x"] + p0[0] + s * d[0], e["y"] + p0[1] + s * d[1], (L0 / n) / per))
        for (d1, d2, f1, f2) in e["diags"]:
            n3 = e["n3l"]; h = (d2 - d1) / n3
            for k in range(n3):
                za, zb = d1 + k * h, d1 + (k + 1) * h
                fa = f1 + (f2 - f1) * (za - d1) / (d2 - d1)
                fb = f1 + (f2 - f1) * (zb - d1) / (d2 - d1)
                F = (fa + fb) / 2 * h; zc = (za + zb) / 2
                for (px, py, wgt) in pts:
                    fric.append((px, py, zc, F * wgt))
    return base, fric


# ---------------------------------------------------------------- Mindlin
def mindlin_w(P, r, z, c, E, nu, soildef=True):
    """Deslocamento vertical de Mindlin (1936): carga P na profundidade c, ponto (r, z).

    soildef=True reproduz a expressao usada no SOILDEF 3.0 (RECARQ.EXE), que tem um
    erro de parenteses no 4o termo:  (3-4v)*((z+c)^2 - 2cz)/R2^3
    em vez do correto                 ((3-4v)*(z+c)^2 - 2cz)/R2^3.
    O erro so afeta cargas enterradas (c > 0); para c = 0 (carga na superficie,
    caso dos pavimentos) as duas formas coincidem com Boussinesq.
    """
    R1 = np.sqrt(r**2 + (z - c)**2)
    R2 = np.sqrt(r**2 + (z + c)**2)
    k = 3 - 4 * nu
    t4 = k * ((z + c)**2 - 2 * c * z) if soildef else k * (z + c)**2 - 2 * c * z
    return P * (1 + nu) / (8 * math.pi * E * (1 - nu)) * (
        k / R1 + (8 * (1 - nu)**2 - k) / R2 + (z - c)**2 / R1**3
        + t4 / R2**3 + 6 * c * z * (z + c)**2 / R2**5)


def settlement(loads, xp, yp, zp, perfil, soildef=True):
    """Steinbrenner: para cada camada abaixo do ponto soma w(topo) - w(base),
    usando o E e o nu da camada.
    soildef=True: como no SOILDEF, a contribuicao de cada carga em cada camada e
    descartada quando negativa (ocorre em camadas acima de cargas mais profundas
    que o ponto - estacas mais longas que a profundidade do ponto)."""
    if not len(loads):
        return 0.0
    L = np.asarray(loads)
    r = np.hypot(L[:, 0] - xp, L[:, 1] - yp); c = L[:, 2]; P = L[:, 3]
    w = 0.0; ztop = 0.0
    for (zb, E, nu) in perfil:
        if zb > zp:
            z1 = max(ztop, zp)
            d = mindlin_w(P, r, z1, c, E, nu, soildef) - mindlin_w(P, r, zb, c, E, nu, soildef)
            w += np.sum(np.maximum(d, 0) if soildef else d)
        ztop = zb
    return float(w)


def run(solo, carga, pontos, base_mode="equal_dr", soildef=True):
    perfis = read_solo(solo); els = read_carga(carga); pts = read_pontos(pontos)
    B, F = [], []
    for e in els:
        b, f = discretize(e, base_mode); B += b; F += f
    B, F = np.array(B), np.array(F)
    out = []
    for (x, y, z, s) in pts:
        wb = settlement(B, x, y, z, perfis[s - 1], soildef)
        wf = settlement(F, x, y, z, perfis[s - 1], soildef)
        out.append((x, y, z, wb, wf, wb + wf))
    return out


if __name__ == "__main__":
    # uso: python soildef.py PASTA [--correto]
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    compat = "--correto" not in sys.argv
    res = run(f"{d}/SOLO.DAT", f"{d}/CARGA.DAT", f"{d}/PONTOS.DAT", soildef=compat)
    with open(f"{d}/RESULTS_PY.DAT", "w") as f:
        for i, (x, y, z, wb, wf, wt) in enumerate(res, 1):
            f.write(f"{i},{wb},{wf},{wt}\n")
            print(f"{i:3d} {x:8.1f} {y:8.1f} {z:9.2f}  {wb:.5f} {wf:.5f} {wt:.5f}")
