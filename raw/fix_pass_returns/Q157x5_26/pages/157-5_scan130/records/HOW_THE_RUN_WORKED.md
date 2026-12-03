# How the run worked: Q157x5_26_157-5_130

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_26_157-5_130

Page: cote 157-5, scan 130. Written by tools/done.py from out/progress.log, 2026-12-03 15:23:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:17:25 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=21
2026-12-03 15:18:35 UTC  CROP  P01 P01_c01.jpg scan_box=1441,221,1569,302 size=700x443
2026-12-03 15:18:35 UTC  CROP  P06 P06_c01.jpg scan_box=785,937,880,1026 size=700x656
2026-12-03 15:18:36 UTC  CROP  P07 P07_c01.jpg scan_box=649,1053,743,1155 size=645x700
2026-12-03 15:18:36 UTC  CROP  P07 P07_c02.jpg scan_box=1141,1089,1375,1182 size=700x278
2026-12-03 15:18:36 UTC  CROP  P10 P10_c01.jpg scan_box=1233,1406,1374,1512 size=700x526
2026-12-03 15:18:36 UTC  CROP  P13 P13_c01.jpg scan_box=718,1620,921,1695 size=700x259 on=G04
2026-12-03 15:18:36 UTC  CROP  P16 P16_c01.jpg scan_box=651,1773,733,1853 size=700x683 on=G04
2026-12-03 15:18:37 UTC  CROP  P18 P18_c01.jpg scan_box=1065,1697,1207,1796 size=700x488
2026-12-03 15:18:37 UTC  CROP  P20 P20_c01.jpg scan_box=860,1949,960,2048 size=700x693
2026-12-03 15:18:37 UTC  CROP  P21 P21_c01.jpg scan_box=689,2063,899,2152 size=700x297
2026-12-03 15:19:18 UTC  CROP  P22 P22_c01.jpg scan_box=27,603,616,1250 size=637x700 on=page.jpg
2026-12-03 15:19:19 UTC  CROP  P07 P07_c03.jpg scan_box=683,1112,1005,1232 size=700x261
2026-12-03 15:20:12 UTC  READINGS  places=10 letters=10 seen_sha256=b8f99d46e99ca0d097ad169ffcc99379a277ec0c05f5309b325e2c4daedc0cf2
2026-12-03 15:22:28 UTC  CROP  P07 P07_c04.jpg scan_box=940,1098,1092,1194 size=700x442
2026-12-03 15:23:50 UTC  APPLY  places=10 changed=7 page_sha256=6110cacc30daf141a76a82dc60b9863c29863e69f000bb6a17e334e481763fef answers_sha256=1307f70e6088a3013f29b5d369eacae570ebb135ba8c404fed0a6963d0e267f4 unknown_commands=0
2026-12-03 15:23:50 UTC  DONE  all conditions hold
```
