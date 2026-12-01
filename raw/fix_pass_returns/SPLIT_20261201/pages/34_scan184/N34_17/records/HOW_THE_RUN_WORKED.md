# How the run worked: N34_17_34_184

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_17_34_184

Page: cote 34, scan 184. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:42:02 UTC  PLACES  places=4 pictures=2 his=0 placed_by_map=5
2026-12-01 17:42:35 UTC  CROP  P02 P02_c01.jpg scan_box=822,131,1090,225 size=700x246
2026-12-01 17:42:35 UTC  CROP  P09 P09_c01.jpg scan_box=358,1124,471,1182 size=700x359
2026-12-01 17:42:35 UTC  CROP  P12 P12_c01.jpg scan_box=807,1326,1115,1416 size=700x205
2026-12-01 17:42:36 UTC  CROP  P13 P13_c01.jpg scan_box=926,1411,1017,1479 size=700x523
2026-12-01 17:42:36 UTC  CROP  P13 P13_c02.jpg scan_box=997,1413,1135,1481 size=700x345
2026-12-01 17:43:51 UTC  READINGS  places=4 letters=8 seen_sha256=de2b47a9efdb6ff91cac0a7bd4039e7e147e34ff9b1c9944ddb1c5a55ec4580c
2026-12-01 17:44:37 UTC  CROP  P09 P09_c02.jpg scan_box=320,1122,553,1242 size=700x361
2026-12-01 17:45:34 UTC  APPLY  places=4 changed=2 page_sha256=89dfe3bf554eb9d1846a3e8056ee7eb70a25a01ca1299134a85049e1810c8bd0 answers_sha256=1839d2e1a13c4b93e33800d1930ae046be1f8db54c3a61cfb1c7e3ff1c803932 unknown_commands=0
2026-12-01 17:45:35 UTC  DONE  all conditions hold
2026-12-01 18:09:48 UTC  DONE  all conditions hold
```
