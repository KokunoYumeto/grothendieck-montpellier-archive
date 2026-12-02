# How the run worked: Q119_01_119_247

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_01_119_247

Page: cote 119, scan 247. Written by tools/done.py from out/progress.log, 2026-12-02 19:44:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 1 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:39:56 UTC  PLACES  places=4 pictures=3 his=0 placed_by_map=4
2026-12-02 19:40:14 UTC  CROP  P01 P01_c01.jpg scan_box=1099,818,1180,873 size=700x475
2026-12-02 19:40:46 UTC  READINGS  places=4 letters=8 seen_sha256=d35eede24642a5aaf89dc7104cedabc723af835359a3aef4f084ea7ccac92d79
2026-12-02 19:41:26 UTC  CROP  X01 X01_c01.jpg scan_box=1361,665,1632,727 size=700x160 on=page.jpg
2026-12-02 19:41:27 UTC  CROP  X02 X02_c01.jpg scan_box=319,1586,696,1644 size=700x108 on=page.jpg
2026-12-02 19:41:53 UTC  APPLY  places=4 changed=1 page_sha256=c40becc051487e50f3d630ed16b964210f7cd8d5b0f49185a448ca569a19ca77 answers_sha256=05c38ed12282afc8ed448ebe890657e6e3e657ae61809eb8065b8a017209bedf unknown_commands=0
2026-12-02 19:41:54 UTC  DONE  all conditions hold
2026-12-02 19:44:33 UTC  DONE  all conditions hold
```
