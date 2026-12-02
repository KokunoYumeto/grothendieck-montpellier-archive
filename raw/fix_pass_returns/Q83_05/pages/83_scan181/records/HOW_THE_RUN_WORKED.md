# How the run worked: Q83_05_83_181

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_05_83_181

Page: cote 83, scan 181. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:05 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=15
2026-12-02 12:35:58 UTC  CROP  P01 P01_c01.jpg scan_box=425,59,782,237 size=700x349
2026-12-02 12:35:58 UTC  CROP  P02 P02_c01.jpg scan_box=885,91,1188,184 size=700x215
2026-12-02 12:35:58 UTC  CROP  P03 P03_c01.jpg scan_box=1211,119,1304,173 size=700x406
2026-12-02 12:35:58 UTC  CROP  P05 P05_c01.jpg scan_box=1227,485,1530,601 size=700x268
2026-12-02 12:35:59 UTC  CROP  P07 P07_c01.jpg scan_box=1013,907,1472,994 size=700x133
2026-12-02 12:35:59 UTC  CROP  P08 P08_c01.jpg scan_box=501,1027,696,1096 size=700x248
2026-12-02 12:35:59 UTC  CROP  P09 P09_c01.jpg scan_box=966,1013,1038,1104 size=554x700
2026-12-02 12:35:59 UTC  CROP  P10 P10_c01.jpg scan_box=1103,1007,1236,1103 size=700x505
2026-12-02 12:36:00 UTC  CROP  P12 P12_c01.jpg scan_box=1047,1167,1363,1244 size=700x171
2026-12-02 12:36:00 UTC  CROP  P13 P13_c01.jpg scan_box=801,1272,1178,1350 size=700x145
2026-12-02 12:36:00 UTC  CROP  P14 P14_c01.jpg scan_box=862,1317,1183,1404 size=700x190
2026-12-02 12:37:34 UTC  READINGS  places=11 letters=19 seen_sha256=fecb2c99785ce740d4122be666f5f59b977f3ab5f93491fbdc8a1d62c9bfe1fe
2026-12-02 12:38:41 UTC  CROP  P02 P02_c02.jpg scan_box=1067,87,1192,178 size=700x510
2026-12-02 12:38:41 UTC  CROP  P10 P10_c02.jpg scan_box=965,1013,1247,1106 size=700x231
2026-12-02 12:40:24 UTC  APPLY  places=11 changed=6 page_sha256=72efd8fcc9c69cb2efc1f102d4537d772723b907cf54dfc4f5b02935b05fd254 answers_sha256=d2c0dbe245b84e7bbdba12bd12587f1aada7acc6c61ca139cdd23550530d1d0f unknown_commands=0
2026-12-02 12:40:25 UTC  DONE  all conditions hold
2026-12-02 12:54:29 UTC  APPLY  places=11 changed=7 page_sha256=a8df43b2c718910b853485b0aa2bcc1c856ccd62b6840b70d214bdaa6ce09346 answers_sha256=0519466360ccdbbc927811f50688df60726b0d026af3eb48836ac1ce67cf5646 unknown_commands=0
2026-12-02 12:54:30 UTC  DONE  all conditions hold
2026-12-02 12:57:13 UTC  DONE  all conditions hold
```
