# How the run worked: FIXA16_43_195

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA16_43_195

Page: cote 43, scan 195. Written by tools/done.py from out/progress.log, 2026-12-01 11:33:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:48:50 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=11
2026-12-01 10:49:13 UTC  CROP  P02 P02_c01.jpg scan_box=378,205,456,289 size=650x700
2026-12-01 10:49:13 UTC  CROP  P03 P03_c01.jpg scan_box=676,533,836,607 size=700x324
2026-12-01 10:49:13 UTC  CROP  P06 P06_c01.jpg scan_box=908,1796,1094,1866 size=700x263
2026-12-01 10:49:14 UTC  CROP  P07 P07_c01.jpg scan_box=1340,1866,1484,1945 size=700x384
2026-12-01 10:49:14 UTC  CROP  P08 P08_c01.jpg scan_box=758,1988,923,2060 size=700x305
2026-12-01 10:49:14 UTC  CROP  P09 P09_c01.jpg scan_box=755,2099,928,2156 size=700x231
2026-12-01 10:49:15 UTC  CROP  P11 P11_c01.jpg scan_box=1283,2144,1646,2221 size=700x148
2026-12-01 10:49:43 UTC  READINGS  places=11 letters=16 seen_sha256=f689beec08ab47c9ba1a6a642e2a64bab824902c9f5e11ba4591f9d1d679e219
2026-12-01 10:49:56 UTC  CROP  P11 P11_c02.jpg scan_box=1278,2151,1425,2218 size=700x319
2026-12-01 10:50:15 UTC  APPLY  places=11 changed=4 page_sha256=6dfa1c45235c57f6a47e4119dd4447c98fa24468305a613a2006795c387a642b answers_sha256=e9d65a599da79b504ad8d7f6a67941e20c93d7fe68aad821b9c70d6fc7dd1e24 unknown_commands=0
2026-12-01 10:50:49 UTC  DONE  all conditions hold
2026-12-01 11:33:58 UTC  DONE  all conditions hold
```
