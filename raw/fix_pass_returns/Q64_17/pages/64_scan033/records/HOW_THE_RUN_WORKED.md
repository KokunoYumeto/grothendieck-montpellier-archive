# How the run worked: Q64_17_64_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_17_64_033

Page: cote 64, scan 33. Written by tools/done.py from out/progress.log, 2026-12-03 15:34:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 2 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:37 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=20
2026-12-03 15:29:47 UTC  CROP  P02 P02_c01.jpg scan_box=544,209,663,291 size=700x482
2026-12-03 15:29:47 UTC  CROP  P02 P02_c02.jpg scan_box=1402,259,1499,313 size=700x390
2026-12-03 15:29:48 UTC  CROP  P03 P03_c01.jpg scan_box=339,307,600,355 size=700x129
2026-12-03 15:29:48 UTC  CROP  P04 P04_c01.jpg scan_box=500,337,602,400 size=700x432
2026-12-03 15:29:48 UTC  CROP  P05 P05_c01.jpg scan_box=1210,328,1372,393 size=700x281
2026-12-03 15:29:48 UTC  CROP  P09 P09_c01.jpg scan_box=1552,478,1651,556 size=700x552
2026-12-03 15:29:49 UTC  CROP  P10 P10_c01.jpg scan_box=1331,565,1535,645 size=700x275
2026-12-03 15:29:49 UTC  CROP  P11 P11_c01.jpg scan_box=824,734,913,798 size=700x503
2026-12-03 15:29:49 UTC  CROP  P11 P11_c02.jpg scan_box=1012,723,1200,793 size=700x261
2026-12-03 15:29:50 UTC  CROP  P12 P12_c01.jpg scan_box=320,995,550,1078 size=700x253
2026-12-03 15:29:50 UTC  CROP  P15 P15_c01.jpg scan_box=631,1630,856,1701 size=700x221
2026-12-03 15:29:50 UTC  CROP  P16 P16_c01.jpg scan_box=288,1703,514,1787 size=700x260
2026-12-03 15:29:50 UTC  CROP  P17 P17_c01.jpg scan_box=516,1783,788,1866 size=700x214
2026-12-03 15:29:51 UTC  CROP  P18 P18_c01.jpg scan_box=1153,1831,1427,1906 size=700x192
2026-12-03 15:29:51 UTC  CROP  P19 P19_c01.jpg scan_box=1159,1893,1317,1994 size=700x447
2026-12-03 15:29:51 UTC  CROP  P20 P20_c01.jpg scan_box=1403,2259,1603,2341 size=700x287
2026-12-03 15:30:47 UTC  READINGS  places=16 letters=32 seen_sha256=2be53be6d3adf08914cf7f28dd3d15e12295340e12e96394924fd6f19cb5f2b6
2026-12-03 15:32:39 UTC  CROP  X01 X01_c01.jpg scan_box=353,40,742,137 size=700x175 on=G01
2026-12-03 15:32:39 UTC  CROP  X02 X02_c01.jpg scan_box=476,2180,964,2242 size=700x89 on=G07
2026-12-03 15:32:39 UTC  CROP  X03 X03_c01.jpg scan_box=592,1523,713,1587 size=700x370 on=G05
2026-12-03 15:34:14 UTC  APPLY  places=16 changed=6 page_sha256=3b65183b7bca653c65fce114af1d217d7960ed9d5ff4647fb7ec8e3187acd4eb answers_sha256=0d9f8fe4d14a0ed1d3a694466f0436f74ae00667568f80e4ecfce108476c7cd6 unknown_commands=0
2026-12-03 15:34:14 UTC  DONE  all conditions hold
```
