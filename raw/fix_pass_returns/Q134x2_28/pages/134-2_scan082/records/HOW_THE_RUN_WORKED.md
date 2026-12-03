# How the run worked: Q134x2_28_134-2_082

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_28_134-2_082

Page: cote 134-2, scan 82. Written by tools/done.py from out/progress.log, 2026-12-03 18:23:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 14 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:15:58 UTC  PLACES  places=20 pictures=8 his=0 placed_by_map=20
2026-12-03 18:17:15 UTC  CROP  P02 P02_c01.jpg scan_box=179,331,312,400 size=700x363 on=page.jpg
2026-12-03 18:17:16 UTC  CROP  P03 P03_c01.jpg scan_box=1357,316,1445,383 size=700x533
2026-12-03 18:17:16 UTC  CROP  P04 P04_c01.jpg scan_box=183,447,316,528 size=700x426 on=page.jpg
2026-12-03 18:17:16 UTC  CROP  P05 P05_c01.jpg scan_box=209,578,292,636 size=700x489
2026-12-03 18:17:16 UTC  CROP  P06 P06_c01.jpg scan_box=215,948,302,1019 size=700x571
2026-12-03 18:17:16 UTC  CROP  P08 P08_c01.jpg scan_box=221,1289,309,1350 size=700x485
2026-12-03 18:17:16 UTC  CROP  P09 P09_c01.jpg scan_box=816,1298,948,1345 size=700x249
2026-12-03 18:17:17 UTC  CROP  P10 P10_c01.jpg scan_box=1603,1292,1673,1343 size=700x510
2026-12-03 18:17:17 UTC  CROP  P11 P11_c01.jpg scan_box=220,1409,310,1473 size=700x498
2026-12-03 18:17:17 UTC  CROP  P12 P12_c01.jpg scan_box=219,1535,313,1598 size=700x469
2026-12-03 18:17:17 UTC  CROP  P13 P13_c01.jpg scan_box=222,1751,302,1823 size=700x630
2026-12-03 18:17:17 UTC  CROP  P14 P14_c01.jpg scan_box=1359,1755,1672,1803 size=700x107
2026-12-03 18:17:17 UTC  CROP  P15 P15_c01.jpg scan_box=1005,2126,1144,2195 size=700x347 on=G08
2026-12-03 18:17:18 UTC  CROP  P15 P15_c02.jpg scan_box=1483,1784,1626,1867 size=700x406
2026-12-03 18:17:18 UTC  CROP  P15 P15_c03.jpg scan_box=903,2120,1002,2192 size=700x509 on=G08
2026-12-03 18:17:18 UTC  CROP  P16 P16_c01.jpg scan_box=224,1870,316,1932 size=700x472
2026-12-03 18:17:18 UTC  CROP  P17 P17_c01.jpg scan_box=456,1864,764,1921 size=700x130
2026-12-03 18:17:18 UTC  CROP  P18 P18_c01.jpg scan_box=643,1886,901,1928 size=700x114 on=G07
2026-12-03 18:17:18 UTC  CROP  P19 P19_c01.jpg scan_box=1601,1931,1669,1976 size=700x463 on=G07
2026-12-03 18:17:19 UTC  CROP  P20 P20_c01.jpg scan_box=424,2031,513,2087 size=700x440
2026-12-03 18:18:23 UTC  READINGS  places=20 letters=40 seen_sha256=38dcdc06c1f048031723cf9697a0c2b02e348643ad1c420fa6f7596b317658e6
2026-12-03 18:19:29 UTC  CROP  X01 X01_c01.jpg scan_box=1141,392,1497,454 size=700x122 on=G02
2026-12-03 18:19:29 UTC  CROP  X02 X02_c01.jpg scan_box=383,779,767,835 size=700x102 on=page.jpg
2026-12-03 18:19:30 UTC  CROP  X03 X03_c01.jpg scan_box=212,1477,414,1539 size=700x215 on=G06
2026-12-03 18:21:35 UTC  APPLY  places=20 changed=7 page_sha256=2aaaa1283c36b23b55c645dcb2d460a18d5df56a735d4a95339b0901d0295793 answers_sha256=79981ec5f0f17cf7513ef5646fba2cb7d2c8f7df2cd2355d473aae2fd44fb829 unknown_commands=0
2026-12-03 18:21:35 UTC  DONE  all conditions hold
2026-12-03 18:23:37 UTC  DONE  all conditions hold
```
