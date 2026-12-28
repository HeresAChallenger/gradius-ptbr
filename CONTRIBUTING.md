# Como contribuir

## Relatar um erro

Use um dos [formulários](../../issues/new/choose). Um erro por relato facilita a correção.

**Não envie ROMs nem links para ROMs**, em relatos ou em pull requests. Capturas de tela podem.

## Corrigir um texto

Os textos em português ficam em `ferramentas/`:

- `textos.py`: título, avisos, fim de jogo e mensagens finais, com linha e coluna de cada um. Só maiúsculas.
- `fonte.py`: desenho das letras e, em `BARRA`, as palavras da barra de poderes. Cada palavra da barra tem até 29 pontos de largura.
- `scc.py`: página de ajuda da versão SCC, com até 80 letras por linha.

As letras Q, X e Z do jogo deram lugar aos acentos e à interrogação, então os textos de `textos.py` não podem usá-las.

## Gerar a ROM e o patch

Com Python 3, a biblioteca Pillow e a sua ROM sem tradução (o programa reconhece qual das duas é):

```sh
cd ferramentas
python3 monta.py entrada.rom saida.rom
python3 bps.py entrada.rom saida.rom novo.bps
```

O `monta.py` para com um erro se um texto não couber no espaço. Os detalhes estão em [docs/notas-tecnicas.md](docs/notas-tecnicas.md).
