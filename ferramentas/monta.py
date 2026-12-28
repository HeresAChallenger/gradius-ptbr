#!/usr/bin/env python3
"""monta.py ENTRADA.rom SAIDA.rom  -  Gradius / Nemesis (MSX, RC-742) em português: original ou versão SCC."""
import sys, zlib, hashlib
from textos import *
from fonte import *
from scc import aplica_scc

def iguala_crc(d, alvo):
    """4 últimos bytes (sem uso) para dar o CRC32 da ROM original, que o MiSTer reconhece."""
    t0 = []
    for i in range(256):
        c = i
        for _ in range(8): c = c >> 1 ^ (0xEDB88320 if c & 1 else 0)
        t0.append(c)
    alto = {c >> 24: i for i, c in enumerate(t0)}
    c = alvo ^ 0xFFFFFFFF
    for _ in range(4):
        i = alto[c >> 24]; c = (c ^ t0[i]) << 8 & 0xFFFFFFFF | i
    d[-4:] = (c ^ zlib.crc32(d[:-4]) ^ 0xFFFFFFFF).to_bytes(4, "little")
    assert zlib.crc32(d) == alvo

def pos(l, c): return (0x3800 + l * 32 + c).to_bytes(2, "little")
def item(t, l, c):
    """Endereço e letras; depois de cada letra acentuada, o acento na linha de cima e a volta."""
    assert c + len(t) <= 32, t
    r = pos(l, c); volta = False
    for i, x in enumerate(t):
        if volta: r += b"\xfe" + pos(l, c + i); volta = False
        if x in COMPOSTA:
            r += bytes([codigo(COMPOSTA[x][0]), 0xFE]) + pos(l - 1, c + i) + bytes([codigo(COMPOSTA[x][1])]); volta = True
        else: r += bytes([codigo(x)])
    return r
def frase(itens): return b"\xfe".join(item(*i) for i in itens) + b"\xff"

def descomprime(d, o, n):
    r = b""
    while len(r) < n:
        c = d[o]; o += 1; k = c & 127; assert k
        if c & 128: r += d[o:o+k]; o += k
        else: r += d[o:o+1] * k; o += 1
    assert len(r) == n and d[o] == 0
    return bytearray(r)

def comprime(b):
    r = bytearray(); lit = bytearray(); i = 0
    def solta():
        while lit: k = min(len(lit), 127); r.append(128 | k); r.extend(lit[:k]); del lit[:k]
    while i < len(b):
        k = 1
        while i + k < len(b) and b[i+k] == b[i] and k < 127: k += 1
        if k >= 3: solta(); r += bytes([k, b[i]])
        else: lit += b[i:i+k]
        i += k
    solta(); return bytes(r)

def barra(orig, l0):
    t = bytearray(orig)
    for cel, texto in BARRA.items():
        g = [M[c].split() for c in texto]
        larg = sum(len(x[0]) for x in g) + len(g) - 1
        assert larg <= 29, texto
        x0 = (31 - larg + 1) // 2
        for l in range(5):
            s = "1" * x0 + "1".join(x[l].replace(".", "1").replace("#", "0") for x in g)
            s = s.ljust(31, "1") + "0"
            for k in range(4): t[(cel * 4 + k) * 8 + l0 + l] = int(s[k*8:k*8+8], 2)
    return bytes(t)

def troca(d, o, antes, depois):
    antes, depois = bytes.fromhex(antes), bytes(depois)
    assert d[o:o+len(antes)] == antes and len(antes) == len(depois), hex(o)
    d[o:o+len(depois)] = depois

def aplica(d, scc):
    T = SCC if scc else ORIGINAL
    tb, fim_tb, tb_cpu = 0x7E70, 0x7FF5, 0xBE70     # fim do banco 3, visto em 0xA000
    p = tb
    def poe(b):
        nonlocal p
        assert p + len(b) <= fim_tb and set(d[p:p+len(b)]) <= {0xFF}, "sem espaço"
        d[p:p+len(b)] = b; e = p - tb + tb_cpu; p += len(b)
        return e.to_bytes(2, "little")
    # ponteiros antigos: (ROM original, versão SCC)
    def aponta(o, op, antigos, novo):
        troca(d, o, op + antigos[scc].to_bytes(2, "little").hex(), bytes.fromhex(op) + novo)
    # telas de 4998/49AF: endereço, letras, FE novo endereço, FF fim
    # (o título é impresso em duas chamadas seguidas: por isso o FF antes da última linha)
    t = T["TITULO"]
    aponta(0x1BCA, "11", (0x57EB, 0x57EB), poe(frase(t[:3]) + frase(t[3:])))
    j1, j2 = poe(frase(T["JOGADOR"][:1])), poe(frase(T["JOGADOR"][1:]))
    aponta(0x13B8, "11", (0x5820, 0x5820), j1); aponta(0x154B, "11", (0x5820, 0x5821), j1)
    aponta(0x1552, "11", (0x582B, 0x582C), j2)
    # FIM DE JOGO e CONTINUAR são um texto só; o segundo também é apagado sozinho
    a = poe(frase([T["FIM"], T["CONTINUA"]])); tam = len(item(*T["FIM"])) + 1
    aponta(0x14E0, "11", (0x5836, 0x5837), a)
    aponta(0x1500, "11", (0x5843, 0x5843), (int.from_bytes(a, "little") + tam).to_bytes(2, "little"))
    # opções piscando quando escolhidas
    aponta(0x138A, "11", (0x5808, 0x5809), poe(frase(t[2:3])))
    aponta(0x138F, "11", (0x5812, 0x5813), poe(frase(t[3:4])))
    # final, letra por letra
    tab = b"".join(poe(frase([f])) for f in FINAL)
    assert d[0xFEA:0xFEC] == b"\xf4\x4f"; d[0xFEA:0xFF4] = tab
    aponta(0xC4B, "21", (0x502E, 0x502E), poe(frase([PARABENS])))
    aponta(0xC70, "21", (0x5040, 0x5040), poe(frase([BONUS])))
    # placar: HI vira MÁX (três caracteres, uma coluna antes)
    hud = d[0x17CE:0x17E1]; assert hud[:4] == bytes.fromhex("f33a0e0f") and hud[-1] == 255
    aponta(0x1632, "11", (0x57CE, 0x57CE), poe(bytes.fromhex("f23a0d0e0f") + hud[4:]))
    # fonte: algarismos em 5906 (0x10 em diante), letras em 596E (0x20 em diante)
    for c in FOLHA:
        k = codigo(c); o = 0x1906 + (k - 0x10) * 8 if k < 0x1D else 0x196E + (k - 0x20) * 8
        d[o:o+8] = desenho(c)
    # barra de poderes, no lugar da original (três rotinas apontam para ela)
    f = comprime(barra(descomprime(d, 0x82C7, 184), 1 if scc else 2)) + b"\0"
    assert len(f) <= 0x8379 - 0x82C7, len(f)
    d[0x82C7:0x82C7+len(f)] = f
    # placar: a lista em 58FD monta os caracteres 0D-14 com letras da fonte. Só HI e P eram usados.
    # Os desenhos novos ficam em 57F0, onde estavam os textos do título.
    mx = b"".join(bytes(int(l[k*8:k*8+8].replace(".", "0").replace("#", "1"), 2) for l in MAX) for k in range(3))
    d[0x17F0:0x17F0+32] = mx + desenho("J")
    troca(d, 0x18ED, "116e59", bytes.fromhex("11e857"))
    troca(d, 0x18FD, "070809" "0d0f101216" "00", bytes([1, 2, 3, 4, 4, 4, 4, 4, 0]))
    if scc: aplica_scc(d, troca)
    print(f"textos: {p-tb} bytes; barra: {len(f)} de 178 bytes")

ROMS = {"e31ac6520e912c27ce96431a1dfb112bf71cb7b9": False, "cb42bebed357fc949577bca39680f766533f4c65": True}
if __name__ == "__main__":
    d = bytearray(open(sys.argv[1], "rb").read())
    scc = ROMS[hashlib.sha1(d).hexdigest()]      # erro aqui = ROM diferente das aceitas
    crc = zlib.crc32(d); aplica(d, scc)
    assert len(set(d[-16:])) == 1; iguala_crc(d, crc)
    open(sys.argv[2], "wb").write(d)
