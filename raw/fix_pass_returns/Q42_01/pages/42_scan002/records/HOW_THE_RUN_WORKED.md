# How the run worked: Q42_01_42_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q42_01_42_002

Page: cote 42, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 8 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:29:18 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=24
2026-12-02 11:30:31 UTC  CROP  P01 P01_c01.jpg scan_box=301,85,374,133 size=700x460
2026-12-02 11:30:31 UTC  CROP  P02 P02_c01.jpg scan_box=288,206,366,260 size=700x485
2026-12-02 11:30:31 UTC  CROP  P03 P03_c01.jpg scan_box=342,280,964,368 size=700x99
2026-12-02 11:30:32 UTC  CROP  P06 P06_c01.jpg scan_box=794,491,964,567 size=700x313
2026-12-02 11:30:32 UTC  CROP  P11 P11_c01.jpg scan_box=167,829,444,895 size=700x167
2026-12-02 11:30:32 UTC  CROP  P12 P12_c01.jpg scan_box=588,820,731,888 size=700x333
2026-12-02 11:30:32 UTC  CROP  P13 P13_c01.jpg scan_box=775,797,1366,867 size=700x83
2026-12-02 11:30:32 UTC  CROP  P14 P14_c01.jpg scan_box=797,1028,964,1091 size=700x264
2026-12-02 11:30:33 UTC  CROP  P15 P15_c01.jpg scan_box=1383,1129,1575,1204 size=700x273
2026-12-02 11:30:33 UTC  CROP  P16 P16_c01.jpg scan_box=837,1233,1056,1304 size=700x227
2026-12-02 11:30:33 UTC  CROP  P17 P17_c01.jpg scan_box=852,1356,952,1428 size=700x504
2026-12-02 11:30:33 UTC  CROP  P19 P19_c01.jpg scan_box=1051,1555,1282,1634 size=700x239
2026-12-02 11:30:33 UTC  CROP  P20 P20_c01.jpg scan_box=499,1661,596,1743 size=700x592
2026-12-02 11:30:34 UTC  CROP  P21 P21_c01.jpg scan_box=1412,1684,1480,1755 size=670x700
2026-12-02 11:30:34 UTC  CROP  P22 P22_c01.jpg scan_box=1154,1863,1222,1919 size=700x576
2026-12-02 11:30:34 UTC  CROP  P23 P23_c01.jpg scan_box=765,1992,914,2045 size=700x249
2026-12-02 11:30:34 UTC  CROP  P24 P24_c01.jpg scan_box=1034,2064,1154,2124 size=700x350
2026-12-02 11:30:34 UTC  CROP  P25 P25_c01.jpg scan_box=19,731,386,1094 size=700x692 on=page.jpg
2026-12-02 11:32:06 UTC  READINGS  places=19 letters=34 seen_sha256=995ef820b4049b9fa30ed636610abda9f0c50bca74e97d6df0fe4de1809c0eb4
2026-12-02 11:35:03 UTC  APPLY  places=19 changed=11 page_sha256=09740a142a0a844329a8531e258dd87fa8265d2f9a928af61e992bb3c4b8ca8c answers_sha256=46675eade8191df3feaff059c3b5ade2449cbee084f78c91f87e85394d5a02de unknown_commands=0
2026-12-02 11:35:03 UTC  DONE  all conditions hold
2026-12-02 12:01:45 UTC  DONE  all conditions hold
```
