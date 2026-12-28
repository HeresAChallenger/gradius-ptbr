# Gradius / Nemesis (MSX): tradução não oficial para português do Brasil

Tradução de fãs de **Gradius** (Konami, 1986, MSX, RC-742), lançado na Europa como **Nemesis**. Traz acentos e cedilha, com letras no estilo da Konami.

Há dois patches: um para a **ROM original** e outro para a **versão SCC**, modificada por fãs para MSX2, com som SCC, rolagem suave e gráficos do arcade.

> **Status: beta 4.** Todos os textos estão traduzidos, mas o jogo ainda não foi jogado inteiro em português. Se você jogar, [relate o que encontrar](../../issues/new/choose).

## O que foi traduzido

- Título, aviso de jogador, fim de jogo e continuação
- Barra de poderes: VELOZ, MÍSSIL, DUPLO, LASER e OPÇÃO
- Placar: 1J, 2J e MÁX
- Mensagens ao terminar o jogo
- Só na versão SCC: tela de carregamento e página de ajuda (segure H ao ligar)

Continuam como no original os logotipos e os códigos secretos que o jogador digita, como HYPER e SHIELD. Na ROM original, o título aparece como GRADIUS em MSX japonês e NEMESIS nos outros.

## O que você precisa

Um arquivo da ROM, feito a partir do seu próprio cartucho. **Este repositório não contém o jogo**, e pedidos de ROM serão fechados.

| | Tamanho | SHA-256 |
|---|---|---|
| ROM original | 131.072 bytes | `3210f8a0f2309dd4b9a89fc2b24d0f178ce4393a0a1f2854fbce545c361261bc` |
| Original em português (beta 4) | 131.072 bytes | `9af40dac7264a3886e083149cb82b191d52260638792316d164ef8dba051b714` |
| Versão SCC (Enhanced 1.01) | 262.144 bytes | `1dee03fb9a42048c1ecd3d05a17a66e4f9cc9267716e4d479908bdc6d54eabbd` |
| Versão SCC em português (beta 4) | 262.144 bytes | `6d9242a84797790ef2969c4357f32a87a6fcbc6f21dca285be6161a6404e2f16` |

## Como aplicar

1. Baixe o patch da sua ROM: [`Gradius-ptbr-beta4-original.bps`](patch/Gradius-ptbr-beta4-original.bps) ou [`Gradius-ptbr-beta4-scc.bps`](patch/Gradius-ptbr-beta4-scc.bps).
2. Abra o [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) no navegador ou o Floating IPS (Flips) no computador. O Lunar IPS não abre arquivos BPS.
3. Escolha a ROM sem tradução e o patch, e salve o resultado com outro nome.

Se o programa avisar que a ROM não confere, compare o SHA-256 dela com o da tabela.

## Como jogar

**openMSX e blueMSX:** abra a ROM nova como cartucho. Na original, escolha o mapper **Konami** (sem SCC). Na versão SCC, escolha um MSX2 e o mapper **Konami SCC**.

**MiSTer FPGA (core MSX):** copie a ROM nova para a pasta de jogos do core e use as mesmas opções da ROM sem tradução.

**Cartucho flash:** use as mesmas opções da ROM sem tradução. O tamanho e o mapper não mudaram.

O CRC32 das ROMs em português é igual ao das ROMs de partida (`4D44255F` na original e `2D7AED82` na SCC). Isso é proposital, porque o MiSTer usa esse número para reconhecer o jogo. Para distinguir as versões, use o SHA-256.

## O que já foi conferido

| Parte | Situação |
|---|---|
| Título, barra de poderes, placar, fim de jogo e ajuda | Vistos no openMSX |
| Mensagens finais | Vistas no openMSX, indo direto para cada tela |
| Partida do começo ao fim | Ainda não feita |
| MiSTer FPGA, MSX real e cartucho flash | Ainda sem teste registrado |

## Encontrou um erro?

[Abra um relato](../../issues/new/choose) se vir erro de português, texto cortado ou travamento. Mande uma foto da tela e diga em que parte do jogo estava. Para propor a correção você mesmo, leia o [CONTRIBUTING.md](CONTRIBUTING.md).

## Créditos e aviso legal

**Projeto e curadoria:** Rafael "Riris" Barbosa ([@HeresAChallenger](https://github.com/HeresAChallenger)).

**Coautoria:** Claude (Anthropic), que fez a maior parte do trabalho técnico e da tradução.

**Versão SCC, segundo os créditos dela:** programação de Victor Martinez, sobre a versão modificada por SHALOM, gráficos e cores de Toni Galvez, vozes de WYZ e ARTRAG, rotina TURBO FIX de FRS. Esta tradução não é oficial deles.

Gradius e Nemesis pertencem à Konami. Este é um projeto de fãs, gratuito, sem fins comerciais e sem vínculo com a Konami nem apoio dela.

As ferramentas têm [licença MIT](LICENSE). A licença não cobre o jogo, nem a tradução dos textos dele.
