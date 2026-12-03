# How the run worked: Q157x5_32_157-5_164

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_32_157-5_164

Page: cote 157-5, scan 164. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:22 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=23
2026-12-03 15:51:45 UTC  CROP  P01 P01_c01.jpg scan_box=592,67,905,175 size=700x242
2026-12-03 15:51:46 UTC  CROP  P02 P02_c01.jpg scan_box=944,129,1111,232 size=700x432
2026-12-03 15:51:47 UTC  CROP  P05 P05_c01.jpg scan_box=1138,324,1507,414 size=700x171
2026-12-03 15:51:47 UTC  CROP  P06 P06_c01.jpg scan_box=832,408,1176,522 size=700x232
2026-12-03 15:51:48 UTC  CROP  P06 P06_c02.jpg scan_box=1207,382,1628,488 size=700x176
2026-12-03 15:51:49 UTC  CROP  P07 P07_c01.jpg scan_box=1202,660,1668,784 size=700x186
2026-12-03 15:51:50 UTC  CROP  P09 P09_c01.jpg scan_box=1058,1071,1481,1159 size=700x146
2026-12-03 15:51:50 UTC  CROP  P10 P10_c01.jpg scan_box=1315,1126,1401,1254 size=470x700
2026-12-03 15:51:51 UTC  CROP  P11 P11_c01.jpg scan_box=1386,1105,1508,1229 size=689x700
2026-12-03 15:51:52 UTC  CROP  P12 P12_c01.jpg scan_box=1126,1201,1527,1296 size=700x166
2026-12-03 15:51:52 UTC  CROP  P14 P14_c01.jpg scan_box=635,1512,714,1594 size=674x700
2026-12-03 15:51:53 UTC  CROP  P15 P15_c01.jpg scan_box=716,1511,1486,1666 size=700x141
2026-12-03 15:51:54 UTC  CROP  P16 P16_c01.jpg scan_box=1340,1589,1634,1692 size=700x245
2026-12-03 15:51:55 UTC  CROP  P21 P21_c01.jpg scan_box=1327,2091,1432,2186 size=700x633
2026-12-03 15:51:55 UTC  CROP  P23 P23_c01.jpg scan_box=341,2267,576,2341 size=700x220
2026-12-03 15:54:09 UTC  CROP  P16 P16_c02.jpg scan_box=1456,1610,1515,1679 size=599x700
2026-12-03 15:54:10 UTC  CROP  P21 P21_c02.jpg scan_box=1506,2230,1668,2322 size=700x398
2026-12-03 15:54:41 UTC  READINGS  places=14 letters=14 seen_sha256=15e4c18fac83874a72af1a8d007445fe9cb022df542484add53d32ba499dadb6
2026-12-03 15:56:30 UTC  CROP  X01 X01_c01.jpg scan_box=1091,898,1260,1006 size=700x447 on=G02
2026-12-03 15:59:00 UTC  APPLY  places=14 changed=13 page_sha256=c325f8d7297584b4c967b4d0de8f486c74b99b0114b7ea8572854fdd7e75abd0 answers_sha256=6f18b58ee7ad565c5304c392529b7e85384af30ad110fa59a0e897286ad04007 unknown_commands=1
2026-12-03 15:59:00 UTC  DONE  all conditions hold
2026-12-03 15:59:57 UTC  DONE  all conditions hold
2026-12-03 15:59:59 UTC  DONE  all conditions hold
```
