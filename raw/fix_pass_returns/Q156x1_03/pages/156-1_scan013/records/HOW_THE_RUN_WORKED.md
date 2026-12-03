# How the run worked: Q156x1_03_156-1_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x1_03_156-1_013

Page: cote 156-1, scan 13. Written by tools/done.py from out/progress.log, 2026-12-03 15:35:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:13 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=17
2026-12-03 15:30:38 UTC  CROP  P03 P03_c01.jpg scan_box=1077,596,1486,721 size=700x214
2026-12-03 15:30:38 UTC  CROP  P05 P05_c01.jpg scan_box=527,1077,690,1203 size=700x541
2026-12-03 15:30:38 UTC  CROP  P05 P05_c02.jpg scan_box=528,1223,733,1326 size=700x352
2026-12-03 15:30:39 UTC  CROP  P06 P06_c01.jpg scan_box=662,1651,1126,1793 size=700x214
2026-12-03 15:30:39 UTC  CROP  P06 P06_c02.jpg scan_box=1101,1648,1665,1815 size=700x207
2026-12-03 15:30:39 UTC  CROP  P08 P08_c01.jpg scan_box=1108,1813,1397,1909 size=700x233
2026-12-03 15:30:40 UTC  CROP  P09 P09_c01.jpg scan_box=613,1811,1101,1910 size=700x142
2026-12-03 15:30:40 UTC  CROP  P10 P10_c01.jpg scan_box=1182,1977,1312,2089 size=700x603 on=G05
2026-12-03 15:30:40 UTC  CROP  P13 P13_c01.jpg scan_box=664,2190,898,2285 size=700x284
2026-12-03 15:30:40 UTC  CROP  P15 P15_c01.jpg scan_box=450,2271,533,2340 size=700x582
2026-12-03 15:30:41 UTC  CROP  P17 P17_c01.jpg scan_box=1404,2258,1561,2335 size=700x343
2026-12-03 15:30:41 UTC  CROP  P18 P18_c01.jpg scan_box=250,1441,733,1901 size=700x667 on=G04
2026-12-03 15:30:41 UTC  CROP  P18 P18_c02.jpg scan_box=21,1778,517,2319 size=642x700 on=G04
2026-12-03 15:32:33 UTC  READINGS  places=11 letters=22 seen_sha256=a6cab65e8148f4f8f92ea48de41dcfcc684164cb144475fcb556e3d33b6e1a31
2026-12-03 15:34:22 UTC  CROP  P05 P05_c03.jpg scan_box=823,1065,929,1176 size=668x700
2026-12-03 15:35:22 UTC  APPLY  places=11 changed=8 page_sha256=1edbc63059688ab15e64ee64fb7bf2068d7a937738e83bffb084d1e4f277010e answers_sha256=deb4f13d05f6f14f7f5a24c00deccc3e6bb3361c65b386afb29a8d550fb61a03 unknown_commands=0
2026-12-03 15:35:22 UTC  DONE  all conditions hold
```
