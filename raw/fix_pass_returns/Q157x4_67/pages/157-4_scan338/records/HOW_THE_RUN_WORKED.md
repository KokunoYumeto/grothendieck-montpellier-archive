# How the run worked: Q157x4_67_157-4_338

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_67_157-4_338

Page: cote 157-4, scan 338. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:43 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=17
2026-12-03 15:48:10 UTC  CROP  P01 P01_c01.jpg scan_box=1275,268,1639,397 size=700x248
2026-12-03 15:48:11 UTC  CROP  P01 P01_c02.jpg scan_box=605,397,1071,473 size=700x114
2026-12-03 15:48:11 UTC  CROP  P02 P02_c01.jpg scan_box=311,457,445,505 size=700x251
2026-12-03 15:48:11 UTC  CROP  P03 P03_c01.jpg scan_box=539,569,662,650 size=700x461
2026-12-03 15:48:11 UTC  CROP  P04 P04_c01.jpg scan_box=734,635,916,679 size=700x169
2026-12-03 15:48:11 UTC  CROP  P06 P06_c01.jpg scan_box=530,734,927,824 size=700x159
2026-12-03 15:48:12 UTC  CROP  P08 P08_c01.jpg scan_box=1211,986,1317,1088 size=700x674
2026-12-03 15:48:12 UTC  CROP  P09 P09_c01.jpg scan_box=900,1087,1043,1192 size=700x514
2026-12-03 15:48:12 UTC  CROP  P13 P13_c01.jpg scan_box=1415,1410,1643,1517 size=700x329
2026-12-03 15:48:12 UTC  CROP  P14 P14_c01.jpg scan_box=624,1546,757,1617 size=700x374
2026-12-03 15:48:13 UTC  CROP  P15 P15_c01.jpg scan_box=562,1624,757,1739 size=700x413
2026-12-03 15:48:13 UTC  CROP  P16 P16_c01.jpg scan_box=334,1751,721,1876 size=700x226
2026-12-03 15:48:13 UTC  CROP  P17 P17_c01.jpg scan_box=456,1912,619,2034 size=700x524
2026-12-03 15:48:13 UTC  CROP  P17 P17_c02.jpg scan_box=1033,1834,1387,1942 size=700x214
2026-12-03 15:50:39 UTC  READINGS  places=12 letters=12 seen_sha256=028c50462b1a78edf6660cab1fdda40f7fb4ba0dcd7903d115c17e8daa21a5dd
2026-12-03 15:52:58 UTC  CROP  X01 X01_c01.jpg scan_box=243,35,906,195 size=700x169 on=page.jpg
2026-12-03 15:55:21 UTC  CROP  X02 X02_c01.jpg scan_box=966,912,1168,984 size=700x250 on=G03
2026-12-03 15:57:03 UTC  APPLY  places=12 changed=8 page_sha256=7ccf2ec9706efbad6acef60a8aa9e75d934d2fe02f2c5129594c2fd796b6d732 answers_sha256=e5770735caf9e7e5e8d7ee86f71ced9233a8dd2fa12ddc160e97a136a7ab7144 unknown_commands=0
2026-12-03 15:57:03 UTC  DONE  all conditions hold
2026-12-03 15:57:29 UTC  DONE  all conditions hold
```
