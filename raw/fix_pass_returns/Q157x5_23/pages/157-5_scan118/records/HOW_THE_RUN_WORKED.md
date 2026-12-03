# How the run worked: Q157x5_23_157-5_118

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_23_157-5_118

Page: cote 157-5, scan 118. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:07:03 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=17
2026-12-03 16:08:08 UTC  CROP  P01 P01_c01.jpg scan_box=573,119,742,237 size=700x489
2026-12-03 16:08:09 UTC  CROP  P01 P01_c02.jpg scan_box=1149,92,1289,219 size=700x635
2026-12-03 16:08:09 UTC  CROP  P02 P02_c01.jpg scan_box=512,546,621,642 size=700x617
2026-12-03 16:08:09 UTC  CROP  P02 P02_c02.jpg scan_box=749,710,1059,816 size=700x239
2026-12-03 16:08:09 UTC  CROP  P02 P02_c03.jpg scan_box=1237,585,1327,687 size=618x700
2026-12-03 16:08:10 UTC  CROP  P05 P05_c01.jpg scan_box=360,1359,482,1456 size=700x557
2026-12-03 16:08:10 UTC  CROP  P06 P06_c01.jpg scan_box=394,1448,474,1549 size=554x700
2026-12-03 16:08:10 UTC  CROP  P07 P07_c01.jpg scan_box=474,1426,572,1527 size=679x700
2026-12-03 16:08:10 UTC  CROP  P09 P09_c01.jpg scan_box=1121,1352,1262,1460 size=700x536
2026-12-03 16:08:10 UTC  CROP  P10 P10_c01.jpg scan_box=1464,1330,1645,1436 size=700x410
2026-12-03 16:08:11 UTC  CROP  P11 P11_c01.jpg scan_box=519,1834,623,1922 size=700x592
2026-12-03 16:08:11 UTC  CROP  P12 P12_c01.jpg scan_box=662,1914,726,1969 size=700x602
2026-12-03 16:08:11 UTC  CROP  P14 P14_c01.jpg scan_box=1201,1853,1321,1930 size=700x449
2026-12-03 16:08:11 UTC  CROP  P15 P15_c01.jpg scan_box=856,1993,1438,2092 size=700x119
2026-12-03 16:08:11 UTC  CROP  P16 P16_c01.jpg scan_box=1404,2071,1516,2143 size=700x450
2026-12-03 16:08:12 UTC  CROP  P17 P17_c01.jpg scan_box=1389,2155,1671,2267 size=700x278
2026-12-03 16:08:12 UTC  CROP  X01 X01_c01.jpg scan_box=1072,1048,1553,1166 size=700x172 on=G03
2026-12-03 16:09:52 UTC  READINGS  places=13 letters=13 seen_sha256=cece0646b9291257e8f8fcd3d41c0d72c4b75ab461e5a4dd665ef806c0123d2b
2026-12-03 16:12:14 UTC  CROP  X02 X02_c01.jpg scan_box=479,280,564,331 size=700x420 on=G02
2026-12-03 16:12:55 UTC  APPLY  places=13 changed=8 page_sha256=9daf855bfec2d95795a52461d79d6758e3aefbaa083dd8ffde65eb8b5f6ba561 answers_sha256=c657c4a45c3952893f2e0ad16ee8efae3fd3b7c01cc8cb1a310321cad320a234 unknown_commands=0
2026-12-03 16:12:55 UTC  DONE  all conditions hold
2026-12-03 16:20:17 UTC  APPLY  places=13 changed=8 page_sha256=9daf855bfec2d95795a52461d79d6758e3aefbaa083dd8ffde65eb8b5f6ba561 answers_sha256=63d5cecc6099b769e8a2eeb03abd56ae826a66af5afb3b459f4726e8192511c2 unknown_commands=0
2026-12-03 16:20:17 UTC  DONE  all conditions hold
2026-12-03 16:25:38 UTC  DONE  all conditions hold
```
