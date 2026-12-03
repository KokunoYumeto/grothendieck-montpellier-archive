# How the run worked: Q157x2_62_157-2_311

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_62_157-2_311

Page: cote 157-2, scan 311. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:06:47 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=19
2026-12-03 16:08:14 UTC  CROP  P02 P02_c01.jpg scan_box=1129,83,1238,175 size=700x591
2026-12-03 16:08:14 UTC  CROP  P04 P04_c01.jpg scan_box=1004,523,1123,601 size=700x459
2026-12-03 16:08:14 UTC  CROP  P05 P05_c01.jpg scan_box=1321,518,1439,596 size=700x463
2026-12-03 16:08:15 UTC  CROP  P08 P08_c01.jpg scan_box=776,694,975,810 size=700x408
2026-12-03 16:08:15 UTC  CROP  P10 P10_c01.jpg scan_box=209,1422,281,1482 size=700x583
2026-12-03 16:08:15 UTC  CROP  P11 P11_c01.jpg scan_box=337,1667,575,1798 size=700x385
2026-12-03 16:08:15 UTC  CROP  P13 P13_c01.jpg scan_box=733,1706,948,1828 size=700x397
2026-12-03 16:08:15 UTC  CROP  P15 P15_c01.jpg scan_box=474,1880,620,2073 size=530x700
2026-12-03 16:08:16 UTC  CROP  P15 P15_c02.jpg scan_box=638,1871,920,2030 size=700x395
2026-12-03 16:08:16 UTC  CROP  P16 P16_c01.jpg scan_box=316,2114,441,2206 size=700x515
2026-12-03 16:08:16 UTC  CROP  P18 P18_c01.jpg scan_box=1207,2115,1601,2212 size=700x172
2026-12-03 16:08:16 UTC  CROP  P20 P20_c01.jpg scan_box=1239,1693,1670,2245 size=547x700 on=G05
2026-12-03 16:10:40 UTC  CROP  P20 P20_c02.jpg scan_box=1400,1713,1667,1934 size=700x579 on=G05
2026-12-03 16:10:41 UTC  CROP  P20 P20_c03.jpg scan_box=1407,1919,1670,2293 size=492x700 on=G05
2026-12-03 16:12:18 UTC  READINGS  places=11 letters=11 seen_sha256=ebbc3842712667518febf061ef50040b84db5ce743a39fc7eb344159afe0c17c
2026-12-03 16:15:36 UTC  APPLY  places=11 changed=9 page_sha256=5ac71fd08e4882d40a5f7b0b63ab28e0c75786404a56921a6998ec98191d6147 answers_sha256=aecfff619419284985f67aa1d8fa31fa2e8a88bc6f315782075a35ed4c4e200c unknown_commands=0
2026-12-03 16:15:36 UTC  DONE  all conditions hold
2026-12-03 16:24:55 UTC  DONE  all conditions hold
```
