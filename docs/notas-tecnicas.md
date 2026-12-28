# Gradius (MSX): notas técnicas

`python3 monta.py ENTRADA.rom SAIDA.rom` reconhece as duas ROMs pelo SHA-1. Textos em `textos.py`, letras em `fonte.py`, telas exclusivas da SCC em `scc.py`.

- Letra = ASCII - 0x20. Texto = [endereço na tela, 2 bytes], letras, FE novo endereço, FF fim. Rotinas: p00:4998 escreve, 49AF apaga, 4E9C escreve letra por letra.
- Os textos novos ficam no fim do banco 3 (ROM 0x7E70), visível nas chamadas (conferido em execução). As instruções que apontam para eles ficam no banco 0.
- O título é impresso em duas chamadas seguidas: precisa de um FF antes da última linha.
- Fonte: algarismos em 0x1906, letras em 0x196E, 8 bytes cada, linha 0 vazia. Acento agudo no código do Q, circunflexo no X, "?" no Z. O acento vai na linha de cima. O traço é usado em "RC-742" (SCC): não substituir.
- Placar: caracteres 0D-14, lista em p00:58FD, desenhos novos em p00:57F0.
- Barra de poderes: p04:62C7 (ROM 0x82C7), comprimida, até 178 bytes. Usada por três rotinas (duas em 53FC/5405 e a tabela em ROM 0xB376).
- SCC: "CARREGANDO..." em ROM 0xD090; ajuda em 0x20D05 (24 x 80) com letras acentuadas nos códigos 0x80 em diante; extras em 0x21E40.
- CRC32 igual ao da entrada pelos 4 últimos bytes. As duas ROMs constam em vampier.db do MSX_MiSTer.
- Final forçado para teste no openMSX: 0xE1D0=1, 0xE1D1=1 e 0xE012=0 em 4AFF; 0xE070 escolhe a mensagem.
- Não testado: MiSTer, partida jogada até o fim.
