# How the run worked: Q10sm_01_12_163

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10sm_01_12_163

Page: cote 12, scan 163. Written by tools/done.py from out/progress.log, 2026-12-02 16:29:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:01:42 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=16
2026-12-02 16:03:45 UTC  CROP  P01 P01_c01.jpg scan_box=1189,124,1668,241 size=700x171
2026-12-02 16:03:45 UTC  CROP  P02 P02_c01.jpg scan_box=615,250,1261,346 size=700x104
2026-12-02 16:03:45 UTC  CROP  P03 P03_c01.jpg scan_box=724,373,952,474 size=700x310
2026-12-02 16:03:46 UTC  CROP  P04 P04_c01.jpg scan_box=971,387,1456,477 size=700x130
2026-12-02 16:03:46 UTC  CROP  P04 P04_c02.jpg scan_box=1438,387,1714,496 size=700x276
2026-12-02 16:03:46 UTC  CROP  P05 P05_c01.jpg scan_box=1215,496,1290,587 size=577x700
2026-12-02 16:03:46 UTC  CROP  P07 P07_c01.jpg scan_box=1088,701,1581,831 size=700x185
2026-12-02 16:03:46 UTC  CROP  P09 P09_c01.jpg scan_box=571,1041,1066,1155 size=700x161
2026-12-02 16:03:46 UTC  CROP  P11 P11_c01.jpg scan_box=1056,1176,1267,1254 size=700x259
2026-12-02 16:03:46 UTC  CROP  P17 P17_c01.jpg scan_box=35,331,311,711 size=508x700
2026-12-02 16:03:47 UTC  CROP  P17 P17_c02.jpg scan_box=15,649,358,1027 size=635x700 on=page.jpg
2026-12-02 16:03:47 UTC  CROP  X01 X01_c01.jpg scan_box=1109,904,1498,1001 size=700x175 on=G03
2026-12-02 16:05:46 UTC  READINGS  places=9 letters=10 seen_sha256=0d8ae40e5e63fd8c8b3ceabfa7485b1cd6756cea920691732f4b68cef1faed76
2026-12-02 16:23:58 UTC  CROP  X02 X02_c01.jpg scan_box=462,1774,745,1849 size=700x186 on=G04
2026-12-02 16:23:58 UTC  CROP  X03 X03_c01.jpg scan_box=896,1347,1212,1472 size=700x277 on=G03
2026-12-02 16:25:47 UTC  APPLY  places=9 changed=6 page_sha256=8aba286f0586a4e2230ec9475146312e87faaf36daa10c3dcc0598261484e09f answers_sha256=5c186b9b609e8e441095edf5f32cc2f595d16e6c8c080030b21e7a376648d4b4 unknown_commands=0
2026-12-02 16:25:47 UTC  DONE  all conditions hold
2026-12-02 16:29:44 UTC  DONE  all conditions hold
```
