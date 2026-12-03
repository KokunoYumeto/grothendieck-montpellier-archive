# How the run worked: Q157x1_46_157-1_235

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_46_157-1_235

Page: cote 157-1, scan 235. Written by tools/done.py from out/progress.log, 2026-12-03 16:30:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 1 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: P16 (none (G02 x0.56)).

## The log

```
2026-12-03 16:13:29 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=19
2026-12-03 16:15:36 UTC  CROP  P02 P02_c01.jpg scan_box=1369,458,1478,531 size=700x469
2026-12-03 16:15:36 UTC  CROP  P09 P09_c01.jpg scan_box=352,1373,704,1481 size=700x215
2026-12-03 16:15:36 UTC  CROP  P10 P10_c01.jpg scan_box=205,1454,530,1545 size=700x196
2026-12-03 16:15:36 UTC  CROP  P12 P12_c01.jpg scan_box=685,1418,956,1502 size=700x217
2026-12-03 16:15:37 UTC  CROP  P13 P13_c01.jpg scan_box=685,1446,1651,1542 size=700x70
2026-12-03 16:15:37 UTC  CROP  P14 P14_c01.jpg scan_box=879,1514,1076,1596 size=700x291
2026-12-03 16:15:37 UTC  CROP  P17 P17_c01.jpg scan_box=404,1698,796,1797 size=700x177 on=G03
2026-12-03 16:15:37 UTC  CROP  P19 P19_c01.jpg scan_box=260,2192,595,2309 size=700x244
2026-12-03 16:15:37 UTC  CROP  P19 P19_c02.jpg scan_box=685,2191,1011,2301 size=700x236
2026-12-03 16:16:11 UTC  CROP  P20 P20_c01.jpg scan_box=11,291,639,886 size=700x663
2026-12-03 16:16:11 UTC  CROP  P20 P20_c02.jpg scan_box=459,0,1014,435 size=700x549
2026-12-03 16:16:11 UTC  CROP  P21 P21_c01.jpg scan_box=3,578,655,1257 size=672x700
2026-12-03 16:16:11 UTC  CROP  P21 P21_c02.jpg scan_box=459,418,906,802 size=700x601
2026-12-03 16:16:12 UTC  CROP  P22 P22_c01.jpg scan_box=0,1500,407,1827 size=700x562
2026-12-03 16:18:30 UTC  CROP  P13 P13_c02.jpg scan_box=1126,1432,1637,1540 size=700x148
2026-12-03 16:18:30 UTC  CROP  P19 P19_c03.jpg scan_box=287,2288,624,2346 size=700x120
2026-12-03 16:19:27 UTC  READINGS  places=13 letters=13 seen_sha256=6740401cbffc96e116514b105cdb20c983a82320fa7cbfceda0dffd1d3566782
2026-12-03 16:26:01 UTC  CROP-REFUSED  P19 used=16 cap=16
2026-12-03 16:30:00 UTC  APPLY  places=13 changed=12 page_sha256=54de4686f42953acf2afe7817bbb87851f903b052014409c455ef27250d606af answers_sha256=f73f16e56c182714dcf7718ab05b73c6c00c9281c1de7d69cecd490ba5de1b15 unknown_commands=0
2026-12-03 16:30:00 UTC  DONE  all conditions hold
2026-12-03 16:30:37 UTC  DONE  all conditions hold
```
