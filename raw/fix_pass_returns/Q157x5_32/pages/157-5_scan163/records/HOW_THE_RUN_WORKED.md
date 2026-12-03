# How the run worked: Q157x5_32_157-5_163

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_32_157-5_163

Page: cote 157-5, scan 163. Written by tools/done.py from out/progress.log, 2026-12-03 15:59:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:28 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=21
2026-12-03 15:44:36 UTC  CROP  P01 P01_c01.jpg scan_box=490,107,602,184 size=700x481
2026-12-03 15:44:36 UTC  CROP  P03 P03_c01.jpg scan_box=1223,94,1402,167 size=700x285
2026-12-03 15:44:37 UTC  CROP  P04 P04_c01.jpg scan_box=1433,334,1658,416 size=700x255
2026-12-03 15:44:38 UTC  CROP  P05 P05_c01.jpg scan_box=1322,496,1646,567 size=700x153
2026-12-03 15:44:39 UTC  CROP  P06 P06_c01.jpg scan_box=1393,521,1498,594 size=700x487
2026-12-03 15:44:39 UTC  CROP  P10 P10_c01.jpg scan_box=230,974,477,1059 size=700x241
2026-12-03 15:44:40 UTC  CROP  P12 P12_c01.jpg scan_box=599,1081,978,1223 size=700x262
2026-12-03 15:44:41 UTC  CROP  P13 P13_c01.jpg scan_box=1306,1100,1506,1237 size=700x480
2026-12-03 15:44:42 UTC  CROP  P15 P15_c01.jpg scan_box=269,1393,1173,1544 size=700x117
2026-12-03 15:44:42 UTC  CROP  P17 P17_c01.jpg scan_box=572,1557,1266,1698 size=700x142
2026-12-03 15:44:43 UTC  CROP  P18 P18_c01.jpg scan_box=1161,1656,1439,1748 size=700x232
2026-12-03 15:44:44 UTC  CROP  P21 P21_c01.jpg scan_box=369,2193,961,2342 size=700x176
2026-12-03 15:44:45 UTC  CROP  P21 P21_c02.jpg scan_box=921,2153,1634,2332 size=700x176
2026-12-03 15:44:46 UTC  CROP  P22 P22_c01.jpg scan_box=20,1070,606,1888 size=501x700 on=G03
2026-12-03 15:46:33 UTC  CROP  P17 P17_c02.jpg scan_box=966,1557,1170,1641 size=700x288
2026-12-03 15:46:34 UTC  CROP  P22 P22_c02.jpg scan_box=15,1360,431,1870 size=571x700 on=G03
2026-12-03 15:47:22 UTC  READINGS  places=13 letters=13 seen_sha256=af1e557b64bbf8a1c9025f1bf914314ed5fe714e9bd3a736d096fcedc9787151
2026-12-03 15:48:54 UTC  CROP  X01 X01_c01.jpg scan_box=317,2129,418,2211 size=700x568 on=G03
2026-12-03 15:50:21 UTC  APPLY  places=13 changed=12 page_sha256=a7bf8be6f6f98a82779d86fad82dd8734bd7384509d92b69d121427e4399a47d answers_sha256=cb8e01497c445e60131ffc58bf730fad1f45b2235c82959d1e4239d3d6691837 unknown_commands=0
2026-12-03 15:50:21 UTC  DONE  all conditions hold
2026-12-03 15:59:59 UTC  DONE  all conditions hold
```
