# How the run worked: Q157x1_31_157-1_159

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_31_157-1_159

Page: cote 157-1, scan 159. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:24 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=22
2026-12-03 15:38:36 UTC  CROP  P03 P03_c01.jpg scan_box=584,320,799,401 size=700x264
2026-12-03 15:38:37 UTC  CROP  P04 P04_c01.jpg scan_box=572,470,1055,568 size=700x142
2026-12-03 15:38:37 UTC  CROP  P04 P04_c02.jpg scan_box=1090,434,1657,554 size=700x148
2026-12-03 15:38:38 UTC  CROP  P06 P06_c01.jpg scan_box=1376,489,1648,555 size=700x170
2026-12-03 15:38:39 UTC  CROP  P10 P10_c01.jpg scan_box=436,1562,566,1681 size=700x641
2026-12-03 15:38:39 UTC  CROP  P11 P11_c01.jpg scan_box=1141,1408,1508,1500 size=700x175
2026-12-03 15:38:40 UTC  CROP  P12 P12_c01.jpg scan_box=1494,1460,1666,1554 size=700x383
2026-12-03 15:38:41 UTC  CROP  P13 P13_c01.jpg scan_box=959,1519,1187,1612 size=700x286 on=G04
2026-12-03 15:38:42 UTC  CROP  P18 P18_c01.jpg scan_box=539,1902,685,1995 size=700x446
2026-12-03 15:38:42 UTC  CROP  P22 P22_c01.jpg scan_box=393,2155,989,2256 size=700x119
2026-12-03 15:38:43 UTC  CROP  P19 P19_c01.jpg scan_box=1302,1812,1521,1905 size=700x297 on=G04
2026-12-03 15:39:39 UTC  READINGS  places=9 letters=9 seen_sha256=b9e6aad324b8de71430ab3bd87fb7804f9ad6481d24a8c00479024d85920df8a
2026-12-03 15:40:48 UTC  CROP  X01 X01_c01.jpg scan_box=1114,309,1214,383 size=700x518 on=G02
2026-12-03 15:41:34 UTC  APPLY  places=9 changed=8 page_sha256=c67bc4117f89b9b57b16fdc5e18440b65a6fc1938cb469f31d965f3aa08ca38b answers_sha256=e271df7c1a9b0c1b1cd4b1796028f9ba000ab1606f4cee769eb018ecffa08e2b unknown_commands=0
2026-12-03 15:41:35 UTC  DONE  all conditions hold
2026-12-03 15:54:36 UTC  DONE  all conditions hold
```
