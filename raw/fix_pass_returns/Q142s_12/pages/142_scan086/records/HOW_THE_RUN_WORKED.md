# How the run worked: Q142s_12_142_086

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_12_142_086

Page: cote 142, scan 86. Written by tools/done.py from out/progress.log, 2026-12-02 15:40:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:35:32 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=22
2026-12-02 15:36:33 UTC  CROP  P02 P02_c01.jpg scan_box=916,182,993,253 size=700x645
2026-12-02 15:36:34 UTC  CROP  P03 P03_c01.jpg scan_box=311,289,589,376 size=700x219
2026-12-02 15:36:34 UTC  CROP  P04 P04_c01.jpg scan_box=744,300,811,345 size=700x470
2026-12-02 15:36:34 UTC  CROP  P05 P05_c01.jpg scan_box=979,282,1061,337 size=700x470
2026-12-02 15:36:34 UTC  CROP  P07 P07_c01.jpg scan_box=1064,563,1294,648 size=700x259
2026-12-02 15:36:34 UTC  CROP  P11 P11_c01.jpg scan_box=642,764,906,846 size=700x217
2026-12-02 15:36:35 UTC  CROP  P17 P17_c01.jpg scan_box=1176,1542,1429,1682 size=700x387
2026-12-02 15:36:35 UTC  CROP  P21 P21_c01.jpg scan_box=1045,1921,1184,1988 size=700x337
2026-12-02 15:36:35 UTC  CROP  P22 P22_c01.jpg scan_box=847,2142,1121,2261 size=700x304
2026-12-02 15:36:35 UTC  CROP  P23 P23_c01.jpg scan_box=6,1086,371,1451 size=700x700 on=G02
2026-12-02 15:36:35 UTC  CROP  P25 P25_c01.jpg scan_box=216,960,592,1197 size=700x441 on=G02
2026-12-02 15:36:36 UTC  CROP  X01 X01_c01.jpg scan_box=273,58,386,140 size=700x508 on=G01
2026-12-02 15:37:23 UTC  CROP  P23 P23_c02.jpg scan_box=6,968,540,1450 size=700x632 on=G02
2026-12-02 15:38:22 UTC  READINGS  places=11 letters=16 seen_sha256=5fe00a1c536abee4340c4ff9e67235469b07c38290fba38820eb53021a47700c
2026-12-02 15:40:59 UTC  APPLY  places=11 changed=5 page_sha256=88bd1e9fff573a5ff20f731224ad40f58d5ffdf1284875c9be75ab47fa291b18 answers_sha256=d460ba5ee17febc5ecbde8af7fb59759567c8a577c842fc848f5f2f381a1a4fe unknown_commands=0
2026-12-02 15:40:59 UTC  DONE  all conditions hold
```
