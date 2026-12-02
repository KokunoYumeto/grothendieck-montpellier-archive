# How the run worked: Q119_13_119_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q119_13_119_142

Page: cote 119, scan 142. Written by tools/done.py from out/progress.log, 2026-12-02 19:22:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 18:54:51 UTC  PLACES  places=3 pictures=6 his=0 placed_by_map=20
2026-12-02 18:55:27 UTC  CROP  P05 P05_c01.jpg scan_box=425,1522,625,1584 size=700x217
2026-12-02 18:55:29 UTC  CROP  P11 P11_c01.jpg scan_box=1436,1659,1602,1731 size=700x304
2026-12-02 18:55:30 UTC  CROP  P19 P19_c01.jpg scan_box=891,2033,1041,2091 size=700x271
2026-12-02 18:56:44 UTC  READINGS  places=3 letters=3 seen_sha256=fc2a0e088ad7c27beb5d59f21898354b5f4f92eb785549c9c0cdfb20ef77397e
2026-12-02 18:58:37 UTC  CROP  P19 P19_c02.jpg scan_box=1334,2024,1455,2101 size=700x445
2026-12-02 18:58:39 UTC  CROP  X01 X01_c01.jpg scan_box=1180,1159,1287,1230 size=700x464 on=G01
2026-12-02 18:59:32 UTC  APPLY  places=3 changed=3 page_sha256=94cb8fb2135e9faa3bea68aea51f38fa6bf161c41ab9e10fa39b9852974b6d9a answers_sha256=dfb7b4c4e21c5b9b40ff21fb3b5c53a7b567c55c2a4d54541b6143abc2214c9b unknown_commands=0
2026-12-02 18:59:32 UTC  DONE  all conditions hold
2026-12-02 19:21:40 UTC  APPLY  places=3 changed=3 page_sha256=94cb8fb2135e9faa3bea68aea51f38fa6bf161c41ab9e10fa39b9852974b6d9a answers_sha256=f2ac76e27f5072bd89283ecfd6903912cdb6a98a4b620e226dae73bc1ea08a85 unknown_commands=0
2026-12-02 19:21:40 UTC  DONE  all conditions hold
2026-12-02 19:22:22 UTC  DONE  all conditions hold
```
