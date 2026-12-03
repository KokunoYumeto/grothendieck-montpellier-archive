# How the run worked: Q157x5_66_157-5_331

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_66_157-5_331

Page: cote 157-5, scan 331. Written by tools/done.py from out/progress.log, 2026-12-03 15:54:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:19 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=16
2026-12-03 15:49:31 UTC  CROP  P01 P01_c01.jpg scan_box=864,218,1146,325 size=700x266
2026-12-03 15:49:31 UTC  CROP  P01 P01_c02.jpg scan_box=1272,208,1508,319 size=700x329
2026-12-03 15:49:31 UTC  CROP  P02 P02_c01.jpg scan_box=794,365,1071,454 size=700x225
2026-12-03 15:49:32 UTC  CROP  P03 P03_c01.jpg scan_box=490,613,760,739 size=700x327
2026-12-03 15:49:32 UTC  CROP  P03 P03_c02.jpg scan_box=919,603,1226,758 size=700x353
2026-12-03 15:49:32 UTC  CROP  P05 P05_c01.jpg scan_box=419,1071,589,1205 size=700x552
2026-12-03 15:49:33 UTC  CROP  P05 P05_c02.jpg scan_box=932,1013,1345,1204 size=700x324
2026-12-03 15:49:33 UTC  CROP  P06 P06_c01.jpg scan_box=1519,1334,1631,1421 size=700x544
2026-12-03 15:49:33 UTC  CROP  P07 P07_c01.jpg scan_box=1071,1513,1411,1633 size=700x247
2026-12-03 15:49:34 UTC  CROP  P08 P08_c01.jpg scan_box=241,1665,906,1823 size=700x166
2026-12-03 15:49:34 UTC  CROP  P09 P09_c01.jpg scan_box=1125,1679,1210,1750 size=700x585
2026-12-03 15:49:35 UTC  CROP  P10 P10_c01.jpg scan_box=1072,1735,1675,1845 size=700x128
2026-12-03 15:49:35 UTC  CROP  P12 P12_c01.jpg scan_box=432,2146,838,2249 size=700x178
2026-12-03 15:49:36 UTC  CROP  P15 P15_c01.jpg scan_box=762,2232,1154,2334 size=700x182
2026-12-03 15:50:49 UTC  CROP  P08 P08_c02.jpg scan_box=1455,1547,1637,1613 size=700x254
2026-12-03 15:51:39 UTC  READINGS  places=11 letters=11 seen_sha256=0d8aa2c5a2b3798f7687d1c1fdf34e9cbbfc4e00a21cfc5031eed7929c14e8ed
2026-12-03 15:54:28 UTC  APPLY  places=11 changed=10 page_sha256=a30c500d66c5f38562318b08d863a984010f56e83b5bb5f71c67c056f7024e09 answers_sha256=f6e95a12b7a90f47c0c9830a45a6a10a77489703a728a24b5af870a73af47217 unknown_commands=0
2026-12-03 15:54:28 UTC  DONE  all conditions hold
```
