# How the run worked: Q142s_13_142_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_13_142_098

Page: cote 142, scan 98. Written by tools/done.py from out/progress.log, 2026-12-02 15:55:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:49:18 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=22
2026-12-02 15:50:06 UTC  CROP  P01 P01_c01.jpg scan_box=1466,33,1563,127 size=700x678
2026-12-02 15:50:07 UTC  CROP  P02 P02_c01.jpg scan_box=325,312,409,414 size=576x700
2026-12-02 15:50:07 UTC  CROP  P04 P04_c01.jpg scan_box=1195,301,1273,375 size=700x664
2026-12-02 15:50:07 UTC  CROP  P05 P05_c01.jpg scan_box=858,342,1661,484 size=700x124
2026-12-02 15:50:07 UTC  CROP  P05 P05_c02.jpg scan_box=280,414,746,597 size=700x275
2026-12-02 15:50:07 UTC  CROP  P06 P06_c01.jpg scan_box=1260,515,1548,628 size=700x275
2026-12-02 15:50:07 UTC  CROP  P07 P07_c01.jpg scan_box=928,661,1124,741 size=700x286
2026-12-02 15:50:07 UTC  CROP  P07 P07_c02.jpg scan_box=623,651,785,756 size=700x454
2026-12-02 15:50:08 UTC  CROP  P09 P09_c01.jpg scan_box=651,915,958,1020 size=700x239
2026-12-02 15:50:08 UTC  CROP  P10 P10_c01.jpg scan_box=318,1046,577,1144 size=700x265
2026-12-02 15:50:08 UTC  CROP  P12 P12_c01.jpg scan_box=664,1063,1012,1146 size=700x167
2026-12-02 15:50:08 UTC  CROP  P12 P12_c02.jpg scan_box=1180,1060,1625,1137 size=700x121
2026-12-02 15:50:08 UTC  CROP  P15 P15_c01.jpg scan_box=1235,1178,1425,1270 size=700x339
2026-12-02 15:50:08 UTC  CROP  P17 P17_c01.jpg scan_box=560,1319,697,1409 size=700x460
2026-12-02 15:50:09 UTC  CROP  P22 P22_c01.jpg scan_box=633,2087,924,2195 size=700x260
2026-12-02 15:50:09 UTC  CROP  P23 P23_c01.jpg scan_box=20,417,275,673 size=697x700 on=G02
2026-12-02 15:51:09 UTC  CROP  P05 P05_c03.jpg scan_box=1427,337,1661,457 size=700x359
2026-12-02 15:51:09 UTC  CROP  P08 P08_c01.jpg scan_box=331,770,609,857 size=700x219
2026-12-02 15:52:08 UTC  READINGS  places=15 letters=22 seen_sha256=5ba2406c73f24488e6516a4a10b15471a52cc279d53a603e095cc4c8778e9833
2026-12-02 15:55:25 UTC  APPLY  places=15 changed=8 page_sha256=3fba87786e6f5cfdbfc2188f3281a360f157188b546b6a5c29fbcce309bd48e4 answers_sha256=4158d3869082ff9ea06c2b2b70687ba948ed17160e162b784b6226406fe26632 unknown_commands=0
2026-12-02 15:55:25 UTC  DONE  all conditions hold
```
