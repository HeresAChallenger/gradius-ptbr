"""Telas que só existem na versão SCC: "LOADING..." e a página de ajuda (segurar H ao ligar)."""
from fonte import desenho
from fonte_base import letra
PONTO = bytes.fromhex("0000000000006060")
AJUDA = {
 0: "NEMESIS (GRADIUS) Versão Melhorada 1.01",
 2: "somente para MSX2 ou superior (CPU Turbo recomendada)",
 3: " Créditos:",
 5: "   - Baseado na versão modificada por SHALOM (gráficos no estilo do arcade)",
 6: "   - Rotina TURBO FIX original de FRS",
 7: "   - Novos gráficos e cores de Toni Galvez",
 8: "   - Conjunto de vozes (com SCC no outro slot) de WYZ/ARTRAG",
 9: "   - Programação de Victor Martinez",
 11: " Para ativar as opções extras, segure estas teclas ao ligar (ou agora):",
 13: "    [F] Alterna a frequência do VDP (50 Hz <-> 60 Hz)",
 14: "    [V] Desativa o conjunto de vozes",
 15: "    [P] Força o som PSG original (recomendado sem CPU Turbo)",
 16: "    [I] Invencível (para covardes)",
 17: "    [T] Simula o Twinbee (RC-740) no outro slot",
 18: "    [D] Inimigos e tiros com velocidade dobrada",
 19: "    [O] Cores originais do MSX1 durante o jogo",
 21: " " * 27 + "VDP detectado:",
 23: " " * 25 + "Aperte [ESPAÇO] para iniciar",
}
CENTRO = (0, 2)

def aplica_scc(d, troca):
    # LOADING... : desenhos no banco 6 (0x5000), mapa de 11 caracteres em p16:67E5
    livre = 0x21E40; cpu = 0x7E40                       # zeros no fim do banco 16
    def poe(b):
        nonlocal livre, cpu
        assert not any(d[livre:livre+len(b)]) and livre + len(b) < 0x22000
        d[livre:livre+len(b)] = b; e = cpu; livre += len(b); cpu += len(b)
        return e.to_bytes(2, "little")
    t = "CARREGANDO..."; un = sorted(set(t))
    g = b"".join(PONTO if c == "." else desenho(c) for c in un)
    assert set(d[0xD090:0xD090+len(g)]) == {0xFF}
    d[0xD090:0xD090+len(g)] = g
    mapa = poe(bytes(un.index(c) + 1 for c in t))
    troca(d, 0x207C7, "210050" "110828" "014000", bytes.fromhex("219050" "110828" "01") + len(g).to_bytes(2, "little"))
    troca(d, 0x207D3, "21e567" "114b39" "010b00", b"\x21" + mapa + bytes.fromhex("114939" "010d00"))
    # ajuda: 24 linhas de 80; as letras acentuadas vão para os códigos 0x80 em diante
    ac = sorted({c for l in AJUDA.values() for c in l if ord(c) > 126})
    for n, l in AJUDA.items():
        assert len(l) <= 80
        l = l.center(80) if n in CENTRO else l.ljust(80)
        o = 0x20D05 + n * 80
        d[o:o+80] = bytes(0x80 + ac.index(c) if c in ac else ord(c) for c in l)
    des = b"".join(bytes(x << 1 & 255 for x in letra(c)) for c in ac)
    # LDIRVM do texto e, depois, dos desenhos (SCREEN 0 de 80 colunas: fonte em 0x1000)
    p = poe(des)
    rot = poe(bytes.fromhex("cd5c00" "21") + p + bytes.fromhex("110014" "01") + len(des).to_bytes(2, "little") + bytes.fromhex("c35c00"))
    troca(d, 0x20853, "cd5c00", b"\xcd" + rot)
