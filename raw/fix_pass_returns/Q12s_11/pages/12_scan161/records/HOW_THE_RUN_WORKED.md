# How the run worked: Q12s_11_12_161

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_11_12_161

Page: cote 12, scan 161. Written by tools/done.py from out/progress.log, 2026-12-02 16:30:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P01 (none (G01 x0.77)).

## The log

```
2026-12-02 16:05:45 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=22
2026-12-02 16:23:18 UTC  CROP  P03 P03_c01.jpg scan_box=272,226,850,312 size=700x104
2026-12-02 16:23:19 UTC  CROP  P12 P12_c01.jpg scan_box=437,938,859,1027 size=700x148
2026-12-02 16:23:19 UTC  CROP  P15 P15_c01.jpg scan_box=1147,1038,1628,1205 size=700x243
2026-12-02 16:23:19 UTC  CROP  P16 P16_c01.jpg scan_box=1309,1285,1635,1454 size=700x363
2026-12-02 16:23:19 UTC  CROP  P19 P19_c01.jpg scan_box=452,1676,861,1781 size=700x180
2026-12-02 16:23:19 UTC  CROP  P19 P19_c02.jpg scan_box=1190,1516,1433,1598 size=700x236
2026-12-02 16:23:19 UTC  CROP  P20 P20_c01.jpg scan_box=1237,1627,1696,1720 size=700x142
2026-12-02 16:23:20 UTC  CROP  P21 P21_c01.jpg scan_box=326,1817,559,1893 size=700x228
2026-12-02 16:23:20 UTC  CROP  P22 P22_c01.jpg scan_box=564,1896,868,1988 size=700x212
2026-12-02 16:23:20 UTC  CROP  P22 P22_c02.jpg scan_box=1336,1839,1534,1915 size=700x269
2026-12-02 16:23:20 UTC  CROP  P23 P23_c01.jpg scan_box=1325,1242,1640,1440 size=700x440 on=G03
2026-12-02 16:23:21 UTC  CROP  X01 X01_c01.jpg scan_box=603,603,788,688 size=700x322 on=G01
2026-12-02 16:24:46 UTC  READINGS  places=9 letters=11 seen_sha256=249b638f3adf433d3d0c24fe8cf1350452623dd2a8e2f50d48543b66be549706
2026-12-02 16:25:36 UTC  CROP  X02 X02_c01.jpg scan_box=1193,1518,1433,1598 size=700x233 on=G03
2026-12-02 16:30:44 UTC  APPLY  places=9 changed=10 page_sha256=221e27d6bfafced0c1450232ca7ae3f1e62862a5b0a495ea363ac7b51923322d answers_sha256=eaa3fc2f9a05d392575daa71a24e45499f49d541313ce8a2e924d6a518cfd646 unknown_commands=0
2026-12-02 16:30:44 UTC  DONE  all conditions hold
2026-12-02 16:30:47 UTC  DONE  all conditions hold
```
