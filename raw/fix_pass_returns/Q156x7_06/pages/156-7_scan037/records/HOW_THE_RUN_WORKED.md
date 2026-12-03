# How the run worked: Q156x7_06_156-7_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_06_156-7_037

Page: cote 156-7, scan 37. Written by tools/done.py from out/progress.log, 2026-12-03 19:31:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:29:12 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=20
2026-12-03 19:29:47 UTC  CROP  P02 P02_c01.jpg scan_box=547,298,793,379 size=700x230
2026-12-03 19:29:47 UTC  CROP  P02 P02_c02.jpg scan_box=880,289,1166,396 size=700x262
2026-12-03 19:29:47 UTC  CROP  P04 P04_c01.jpg scan_box=791,708,1041,803 size=700x266
2026-12-03 19:29:47 UTC  CROP  P05 P05_c01.jpg scan_box=335,915,707,1035 size=700x226
2026-12-03 19:29:47 UTC  CROP  P06 P06_c01.jpg scan_box=1106,892,1378,1017 size=700x322
2026-12-03 19:29:47 UTC  CROP  P07 P07_c01.jpg scan_box=1433,869,1656,987 size=700x370
2026-12-03 19:29:48 UTC  CROP  P08 P08_c01.jpg scan_box=641,1019,803,1109 size=700x389
2026-12-03 19:29:48 UTC  CROP  P09 P09_c01.jpg scan_box=571,1150,770,1249 size=700x348
2026-12-03 19:29:48 UTC  CROP  P09 P09_c02.jpg scan_box=1415,1185,1496,1262 size=700x665
2026-12-03 19:29:48 UTC  CROP  P10 P10_c01.jpg scan_box=325,1317,441,1422 size=700x634
2026-12-03 19:29:48 UTC  CROP  P11 P11_c01.jpg scan_box=581,1334,706,1402 size=700x381
2026-12-03 19:29:48 UTC  CROP  P12 P12_c01.jpg scan_box=1345,1462,1433,1547 size=700x676
2026-12-03 19:29:48 UTC  CROP  P13 P13_c01.jpg scan_box=1388,1411,1618,1529 size=700x359
2026-12-03 19:29:49 UTC  CROP  P15 P15_c01.jpg scan_box=1147,1770,1639,1917 size=700x209
2026-12-03 19:29:49 UTC  CROP  P16 P16_c01.jpg scan_box=656,1928,787,1996 size=700x363
2026-12-03 19:29:49 UTC  CROP  P17 P17_c01.jpg scan_box=1088,1914,1242,1978 size=700x291
2026-12-03 19:29:49 UTC  CROP  P18 P18_c01.jpg scan_box=1465,1985,1627,2076 size=700x393
2026-12-03 19:29:49 UTC  CROP  P19 P19_c01.jpg scan_box=491,2079,572,2172 size=610x700
2026-12-03 19:29:49 UTC  CROP  P20 P20_c01.jpg scan_box=1001,2066,1522,2164 size=700x132
2026-12-03 19:30:12 UTC  READINGS  places=17 letters=32 seen_sha256=953dd6de6f8ad8b8ba5a885be91996a3ae528ef1b24bde4e61f948cd47256d53
2026-12-03 19:30:45 UTC  CROP  X01 X01_c01.jpg scan_box=598,2173,1158,2349 size=700x220 on=page.jpg
2026-12-03 19:30:45 UTC  CROP  X02 X02_c01.jpg scan_box=1137,2173,1669,2349 size=700x232 on=page.jpg
2026-12-03 19:31:17 UTC  APPLY  places=17 changed=10 page_sha256=157358369d9a3a1f1ad51a71d360efeab571d326dde2b9821447f1d0a71df139 answers_sha256=3a53a0f51314538abcf49f178c49766c950d9e58d830830c53ffd5c0997c1a7c unknown_commands=0
2026-12-03 19:31:17 UTC  DONE  all conditions hold
```
