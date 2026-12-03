# How the run worked: Q157x5_43_157-5_218

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_43_157-5_218

Page: cote 157-5, scan 218. Written by tools/done.py from out/progress.log, 2026-12-03 16:06:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:20 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=21
2026-12-03 15:39:37 UTC  CROP  P02 P02_c01.jpg scan_box=567,216,653,290 size=700x602
2026-12-03 15:39:37 UTC  CROP  P04 P04_c01.jpg scan_box=260,506,352,587 size=700x616
2026-12-03 15:39:37 UTC  CROP  P06 P06_c01.jpg scan_box=262,851,530,967 size=700x303
2026-12-03 15:39:38 UTC  CROP  P07 P07_c01.jpg scan_box=528,958,1181,1098 size=700x150
2026-12-03 15:39:38 UTC  CROP  P08 P08_c01.jpg scan_box=259,1107,768,1204 size=700x133
2026-12-03 15:39:38 UTC  CROP  P09 P09_c01.jpg scan_box=1219,1018,1431,1098 size=700x264
2026-12-03 15:39:38 UTC  CROP  P11 P11_c01.jpg scan_box=683,1239,897,1331 size=700x301
2026-12-03 15:39:39 UTC  CROP  P14 P14_c01.jpg scan_box=985,1553,1150,1645 size=700x390
2026-12-03 15:39:39 UTC  CROP  P16 P16_c01.jpg scan_box=1443,1599,1580,1697 size=700x501
2026-12-03 15:39:39 UTC  CROP  P19 P19_c01.jpg scan_box=1128,2147,1646,2259 size=700x151
2026-12-03 15:39:39 UTC  CROP  P20 P20_c01.jpg scan_box=803,2238,1108,2323 size=700x195
2026-12-03 15:39:39 UTC  CROP  P21 P21_c01.jpg scan_box=1297,2213,1639,2322 size=700x223
2026-12-03 15:41:35 UTC  CROP  P14 P14_c02.jpg scan_box=941,1464,1448,1639 size=700x242
2026-12-03 15:41:59 UTC  READINGS  places=12 letters=12 seen_sha256=5ff608103769f4b00c44c9726a9296ac335cab5a40cc03cd3cbe9111b5476457
2026-12-03 15:45:01 UTC  CROP  P14 P14_c03.jpg scan_box=1234,1483,1409,1540 size=700x228
2026-12-03 15:46:35 UTC  CROP  X01 X01_c01.jpg scan_box=257,579,616,677 size=700x191 on=G01
2026-12-03 15:49:58 UTC  APPLY  places=12 changed=11 page_sha256=e21a2256cd33e9daeaa7052b2cc19d6bc715d1b7e15108e223cb2c69002931d0 answers_sha256=941ed61e3c92f39b6b20fde88c8cc5816ee906c8f9a3b8b77968a3ddba86e2b4 unknown_commands=0
2026-12-03 15:49:59 UTC  DONE  all conditions hold
2026-12-03 16:06:34 UTC  DONE  all conditions hold
```
