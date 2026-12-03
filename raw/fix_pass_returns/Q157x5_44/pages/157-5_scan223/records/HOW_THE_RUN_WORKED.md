# How the run worked: Q157x5_44_157-5_223

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_44_157-5_223

Page: cote 157-5, scan 223. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:34:21 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=28
2026-12-03 15:35:20 UTC  CROP  P01 P01_c01.jpg scan_box=862,72,1138,153 size=700x205
2026-12-03 15:35:20 UTC  CROP  P02 P02_c01.jpg scan_box=1348,72,1425,132 size=700x545
2026-12-03 15:35:20 UTC  CROP  P05 P05_c01.jpg scan_box=1486,211,1634,283 size=700x341
2026-12-03 15:35:20 UTC  CROP  P07 P07_c01.jpg scan_box=184,407,514,533 size=700x267
2026-12-03 15:35:21 UTC  CROP  P09 P09_c01.jpg scan_box=207,611,515,720 size=700x248
2026-12-03 15:35:21 UTC  CROP  P11 P11_c01.jpg scan_box=203,959,322,1062 size=700x606
2026-12-03 15:35:22 UTC  CROP  P12 P12_c01.jpg scan_box=50,1208,413,1372 size=700x316
2026-12-03 15:35:22 UTC  CROP  P13 P13_c01.jpg scan_box=367,1229,559,1379 size=700x547
2026-12-03 15:35:22 UTC  CROP  P15 P15_c01.jpg scan_box=1169,1087,1597,1215 size=700x209
2026-12-03 15:35:22 UTC  CROP  P17 P17_c01.jpg scan_box=407,1672,971,1832 size=700x199
2026-12-03 15:35:23 UTC  CROP  P20 P20_c01.jpg scan_box=1354,1685,1664,1850 size=700x373
2026-12-03 15:35:23 UTC  CROP  P22 P22_c01.jpg scan_box=237,2002,318,2094 size=616x700
2026-12-03 15:35:24 UTC  CROP  P24 P24_c01.jpg scan_box=381,2063,674,2147 size=700x201
2026-12-03 15:35:24 UTC  CROP  P25 P25_c01.jpg scan_box=707,1978,994,2070 size=700x224
2026-12-03 15:35:25 UTC  CROP  P26 P26_c01.jpg scan_box=295,2216,419,2299 size=700x469
2026-12-03 15:35:25 UTC  CROP  P28 P28_c01.jpg scan_box=365,2274,462,2344 size=700x505
2026-12-03 15:37:02 UTC  CROP  P12 P12_c02.jpg scan_box=1295,1045,1542,1162 size=700x332
2026-12-03 15:37:03 UTC  CROP  P17 P17_c02.jpg scan_box=976,1637,1416,1745 size=700x172
2026-12-03 15:37:44 UTC  READINGS  places=16 letters=16 seen_sha256=40479bf0ed0761f1f2f18b1dbf3ed2c20817a27eec797e8841c6f910b3b6d42b
2026-12-03 15:41:49 UTC  APPLY  places=16 changed=12 page_sha256=73354d6c87b8532dc78505a2f35e5f4c586c566ff3bc0e5268b4aa4c9c18884a answers_sha256=55711c253f834a3310d1a9a944d9e9c69a0a9349abfa8129376c517e6ba69067 unknown_commands=0
2026-12-03 15:41:50 UTC  DONE  all conditions hold
2026-12-03 15:53:39 UTC  APPLY  places=16 changed=12 page_sha256=72012ed079abfebb4d52516b16baebaecff413ab4f491e045546db0d224bea0b answers_sha256=56e4bcf9cde11c5fe5d5fcfadf5a3d9623bbb9c3f549b63ad21571790525da2e unknown_commands=0
2026-12-03 15:53:39 UTC  DONE  all conditions hold
2026-12-03 15:54:52 UTC  APPLY  places=16 changed=12 page_sha256=72012ed079abfebb4d52516b16baebaecff413ab4f491e045546db0d224bea0b answers_sha256=093a3c6aeb0e3abee38c86be568d8484dfdcb7019ba86c4a70a3851823350dc6 unknown_commands=0
2026-12-03 15:54:52 UTC  DONE  all conditions hold
2026-12-03 15:59:33 UTC  DONE  all conditions hold
```
