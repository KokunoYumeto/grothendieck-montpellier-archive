# How the run worked: Q7_50_7_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q7_50_7_047

Page: cote 7, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 11:59:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:24:18 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=14
2026-12-02 11:25:28 UTC  CROP  P01 P01_c01.jpg scan_box=1428,115,1544,170 size=700x332
2026-12-02 11:25:29 UTC  CROP  P02 P02_c01.jpg scan_box=549,199,1257,297 size=700x97
2026-12-02 11:25:29 UTC  CROP  P03 P03_c01.jpg scan_box=380,418,773,500 size=700x146
2026-12-02 11:25:29 UTC  CROP  P04 P04_c01.jpg scan_box=1235,509,1419,584 size=700x285
2026-12-02 11:25:29 UTC  CROP  P05 P05_c01.jpg scan_box=231,611,719,722 size=700x159
2026-12-02 11:25:29 UTC  CROP  P06 P06_c01.jpg scan_box=613,854,913,939 size=700x198
2026-12-02 11:25:30 UTC  CROP  P07 P07_c01.jpg scan_box=1479,844,1667,935 size=700x339
2026-12-02 11:25:30 UTC  CROP  P08 P08_c01.jpg scan_box=476,946,566,1029 size=700x646
2026-12-02 11:25:30 UTC  CROP  P10 P10_c01.jpg scan_box=1428,958,1648,1039 size=700x258
2026-12-02 11:25:30 UTC  CROP  P12 P12_c01.jpg scan_box=260,1200,446,1300 size=700x376
2026-12-02 11:25:30 UTC  CROP  P13 P13_c01.jpg scan_box=171,1476,375,1640 size=700x563
2026-12-02 11:25:31 UTC  CROP  P13 P13_c02.jpg scan_box=355,1454,896,1567 size=700x146
2026-12-02 11:25:31 UTC  CROP  P14 P14_c01.jpg scan_box=621,1886,888,1984 size=700x257
2026-12-02 11:26:09 UTC  READINGS  places=13 letters=25 seen_sha256=ccc25eb08fd6f653b2ff49cdb40a1a8650bb1c73ab7c59c1ccdbb17bfb7856fc
2026-12-02 11:27:04 UTC  CROP  P03 P03_c02.jpg scan_box=671,412,752,495 size=683x700
2026-12-02 11:27:04 UTC  CROP  P13 P13_c03.jpg scan_box=844,1524,1167,1597 size=700x158
2026-12-02 11:28:20 UTC  APPLY  places=13 changed=3 page_sha256=28c71d1126ea6b3391b5229b0faaa4f70f0b1c916be9d242630ad937dea4f2ef answers_sha256=1c5334cc59bc7e85217a7e2db12802ba34bcd618a25320e2fc5028858c8bd155 unknown_commands=0
2026-12-02 11:28:20 UTC  DONE  all conditions hold
2026-12-02 11:59:04 UTC  DONE  all conditions hold
```
