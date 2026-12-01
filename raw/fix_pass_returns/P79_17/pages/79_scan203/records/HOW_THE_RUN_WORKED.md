# How the run worked: P79_17_79_203

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_17_79_203

Page: cote 79, scan 203. Written by tools/done.py from out/progress.log, 2026-12-01 18:39:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:34:33 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=17
2026-12-01 18:35:24 UTC  CROP  P01 P01_c01.jpg scan_box=274,63,403,126 size=700x342
2026-12-01 18:35:25 UTC  CROP  P02 P02_c01.jpg scan_box=1137,71,1221,158 size=676x700
2026-12-01 18:35:25 UTC  CROP  P03 P03_c01.jpg scan_box=741,184,1153,259 size=700x127
2026-12-01 18:35:26 UTC  CROP  P04 P04_c01.jpg scan_box=892,356,982,428 size=700x560
2026-12-01 18:35:26 UTC  CROP  P05 P05_c01.jpg scan_box=1169,457,1272,535 size=700x530
2026-12-01 18:35:27 UTC  CROP  P06 P06_c01.jpg scan_box=1408,531,1532,630 size=700x559
2026-12-01 18:35:28 UTC  CROP  P07 P07_c01.jpg scan_box=844,695,1122,780 size=700x214
2026-12-01 18:35:28 UTC  CROP  P08 P08_c01.jpg scan_box=719,873,933,965 size=700x301
2026-12-01 18:35:29 UTC  CROP  P09 P09_c01.jpg scan_box=576,995,702,1168 size=510x700
2026-12-01 18:35:29 UTC  CROP  P09 P09_c02.jpg scan_box=943,960,1230,1059 size=700x241
2026-12-01 18:35:30 UTC  CROP  P10 P10_c01.jpg scan_box=891,1183,965,1248 size=700x615
2026-12-01 18:35:30 UTC  CROP  P11 P11_c01.jpg scan_box=843,1267,1031,1348 size=700x302
2026-12-01 18:35:30 UTC  CROP  P11 P11_c02.jpg scan_box=669,1348,1042,1441 size=700x175
2026-12-01 18:35:31 UTC  CROP  P12 P12_c01.jpg scan_box=862,1531,1171,1658 size=700x288
2026-12-01 18:35:31 UTC  CROP  P13 P13_c01.jpg scan_box=843,1609,1008,1682 size=700x310
2026-12-01 18:35:31 UTC  CROP  P13 P13_c02.jpg scan_box=1362,1748,1654,1828 size=700x192 on=G05
2026-12-01 18:35:31 UTC  CROP  P14 P14_c01.jpg scan_box=1242,1903,1527,1996 size=700x228
2026-12-01 18:35:32 UTC  CROP  P14 P14_c02.jpg scan_box=1445,1985,1653,2058 size=700x246
2026-12-01 18:35:32 UTC  CROP  P15 P15_c01.jpg scan_box=268,2096,533,2156 size=700x158
2026-12-01 18:35:33 UTC  CROP  P16 P16_c01.jpg scan_box=382,2146,531,2210 size=700x301
2026-12-01 18:35:34 UTC  CROP  P17 P17_c01.jpg scan_box=865,2126,1107,2253 size=700x367
2026-12-01 18:35:35 UTC  CROP  P17 P17_c02.jpg scan_box=1167,2111,1354,2237 size=700x472
2026-12-01 18:35:35 UTC  CROP  P18 P18_c01.jpg scan_box=60,1829,400,2063 size=700x482
2026-12-01 18:36:37 UTC  READINGS  places=18 letters=35 seen_sha256=08dba284be0f46a207ddb631e8586405f4037db815c7e5dd03e6267e96194ab1
2026-12-01 18:37:46 UTC  CROP  P08 P08_c02.jpg scan_box=832,872,959,970 size=700x540
2026-12-01 18:37:47 UTC  CROP  P17 P17_c03.jpg scan_box=991,2137,1107,2212 size=700x453
2026-12-01 18:39:13 UTC  APPLY  places=18 changed=5 page_sha256=f3d0b6371f6dc9a5cafe874d37b10eb0b3cdbb0cab1e9d97c0201300bea3e502 answers_sha256=43cad09de4419ba83c33159067b4d8f6ca68e5a921441094aaf4ae920d44f114 unknown_commands=0
2026-12-01 18:39:13 UTC  DONE  all conditions hold
```
