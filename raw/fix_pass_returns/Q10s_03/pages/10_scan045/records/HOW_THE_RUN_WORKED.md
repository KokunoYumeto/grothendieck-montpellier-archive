# How the run worked: Q10s_03_10_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_03_10_045

Page: cote 10, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 2 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| HIS | 1 |
| INK | 5 |
| PAGE | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |

Flags (out/flags.tsv): 6.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:36 UTC  PLACES  places=10 pictures=7 his=2 placed_by_map=26
2026-12-02 15:49:44 UTC  CROP  P05 P05_c01.jpg scan_box=764,210,1063,306 size=700x225
2026-12-02 15:49:44 UTC  CROP  P06 P06_c01.jpg scan_box=825,291,1217,432 size=700x252
2026-12-02 15:49:45 UTC  CROP  P10 P10_c01.jpg scan_box=863,595,921,665 size=580x700
2026-12-02 15:49:45 UTC  CROP  P11 P11_c01.jpg scan_box=309,649,521,724 size=700x248
2026-12-02 15:49:45 UTC  CROP  P12 P12_c01.jpg scan_box=181,719,569,811 size=700x166
2026-12-02 15:49:45 UTC  CROP  P19 P19_c01.jpg scan_box=875,1387,995,1473 size=700x502
2026-12-02 15:49:45 UTC  CROP  P24 P24_c01.jpg scan_box=723,1530,893,1597 size=700x276
2026-12-02 15:49:46 UTC  CROP  P25 P25_c01.jpg scan_box=637,1600,1032,1681 size=700x144
2026-12-02 15:49:46 UTC  CROP  P26 P26_c01.jpg scan_box=184,1748,760,1951 size=700x247
2026-12-02 15:49:46 UTC  CROP  P28 P28_c01.jpg scan_box=18,616,178,919 size=370x700 on=page.jpg
2026-12-02 15:50:30 UTC  CROP  P24 P24_c02.jpg scan_box=669,1454,777,1523 size=700x447 on=G06
2026-12-02 15:51:12 UTC  READINGS  places=10 letters=14 seen_sha256=5032b69997ee0b280fc0964d519942d95210599eeb968bec51b47f4dd5f00a82
2026-12-02 15:52:14 UTC  CROP  P05 P05_c02.jpg scan_box=562,225,691,275 size=700x271
2026-12-02 15:52:14 UTC  CROP  P13 P13_c01.jpg scan_box=844,720,1172,809 size=700x190
2026-12-02 15:52:15 UTC  CROP  P21 P21_c01.jpg scan_box=1039,1450,1358,1537 size=700x191
2026-12-02 15:52:15 UTC  CROP  X01 X01_c01.jpg scan_box=15,624,185,919 size=403x700 on=page.jpg
2026-12-02 15:52:44 UTC  CROP  P18 P18_c01.jpg scan_box=1401,1315,1638,1388 size=700x216
2026-12-02 15:53:41 UTC  APPLY  places=10 changed=2 page_sha256=b82eae38cb71cc88bda2dfbaf5d211d48b03895880863c9086aa29319d3f4b02 answers_sha256=47fddbffa741a32934d233c58349abcf610787f7ba3712bc93f247e3b0d44663 unknown_commands=0
2026-12-02 15:53:41 UTC  DONE  all conditions hold
```
