# How the run worked: Q157x1_41_157-1_207

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_41_157-1_207

Page: cote 157-1, scan 207. Written by tools/done.py from out/progress.log, 2026-12-03 15:50:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:06 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=30
2026-12-03 15:46:57 UTC  CROP  P03 P03_c01.jpg scan_box=501,468,642,534 size=700x328
2026-12-03 15:46:57 UTC  CROP  P04 P04_c01.jpg scan_box=842,465,924,531 size=700x563
2026-12-03 15:46:58 UTC  CROP  P05 P05_c01.jpg scan_box=1175,616,1330,687 size=700x321
2026-12-03 15:46:58 UTC  CROP  P08 P08_c01.jpg scan_box=360,943,491,1030 size=700x465
2026-12-03 15:46:58 UTC  CROP  P12 P12_c01.jpg scan_box=1535,1149,1639,1245 size=700x646
2026-12-03 15:46:58 UTC  CROP  P21 P21_c01.jpg scan_box=254,1955,593,2060 size=700x217
2026-12-03 15:46:59 UTC  CROP  P21 P21_c02.jpg scan_box=578,1904,797,2011 size=700x342
2026-12-03 15:46:59 UTC  CROP  P22 P22_c01.jpg scan_box=1393,1832,1561,1974 size=700x592
2026-12-03 15:46:59 UTC  CROP  P23 P23_c01.jpg scan_box=438,2022,568,2154 size=689x700
2026-12-03 15:47:00 UTC  CROP  P24 P24_c01.jpg scan_box=823,1981,1277,2089 size=700x167
2026-12-03 15:47:00 UTC  CROP  P30 P30_c01.jpg scan_box=1232,2139,1417,2248 size=700x412
2026-12-03 15:48:10 UTC  READINGS  places=10 letters=10 seen_sha256=4c9f24983c07aae0050022de3fc74f61357c50de9fe12b6f669eafd19db5119e
2026-12-03 15:48:46 UTC  CROP  X01 X01_c01.jpg scan_box=1149,534,1239,586 size=700x404 on=G02
2026-12-03 15:48:46 UTC  CROP  X02 X02_c01.jpg scan_box=732,2193,882,2263 size=700x327 on=G04
2026-12-03 15:50:36 UTC  APPLY  places=10 changed=7 page_sha256=87eea671646026c10c9edc544eb325f9e84e5ff43996dc3454a3f51149de9df4 answers_sha256=effea966645a9243978630e1e782f5c8c2161ea6058f8aee0156db5bf87d32da unknown_commands=0
2026-12-03 15:50:36 UTC  DONE  all conditions hold
```
