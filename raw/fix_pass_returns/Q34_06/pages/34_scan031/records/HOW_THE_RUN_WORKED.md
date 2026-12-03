# How the run worked: Q34_06_34_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_06_34_031

Page: cote 34, scan 31. Written by tools/done.py from out/progress.log, 2026-12-03 11:56:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 19 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 15 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:51:30 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=28
2026-12-03 11:52:23 UTC  CROP  P02 P02_c01.jpg scan_box=755,42,1218,127 size=700x129
2026-12-03 11:52:23 UTC  CROP  P05 P05_c01.jpg scan_box=703,141,848,217 size=700x367
2026-12-03 11:52:23 UTC  CROP  P06 P06_c01.jpg scan_box=857,131,1323,274 size=700x215
2026-12-03 11:52:23 UTC  CROP  P07 P07_c01.jpg scan_box=876,278,1059,339 size=700x233
2026-12-03 11:52:23 UTC  CROP  P09 P09_c01.jpg scan_box=1411,274,1611,339 size=700x228
2026-12-03 11:52:24 UTC  CROP  P11 P11_c01.jpg scan_box=721,352,1099,429 size=700x143
2026-12-03 11:52:24 UTC  CROP  P12 P12_c01.jpg scan_box=622,432,900,511 size=700x199
2026-12-03 11:52:24 UTC  CROP  P14 P14_c01.jpg scan_box=1015,524,1160,601 size=700x372
2026-12-03 11:52:24 UTC  CROP  P16 P16_c01.jpg scan_box=586,603,896,679 size=700x172
2026-12-03 11:52:24 UTC  CROP  P17 P17_c01.jpg scan_box=1161,596,1347,668 size=700x271
2026-12-03 11:52:24 UTC  CROP  P18 P18_c01.jpg scan_box=220,779,690,864 size=700x127
2026-12-03 11:52:25 UTC  CROP  P19 P19_c01.jpg scan_box=731,755,940,821 size=700x221
2026-12-03 11:52:25 UTC  CROP  P21 P21_c01.jpg scan_box=242,967,479,1022 size=700x162
2026-12-03 11:52:25 UTC  CROP  P25 P25_c01.jpg scan_box=506,1139,678,1213 size=700x301
2026-12-03 11:52:25 UTC  CROP  P26 P26_c01.jpg scan_box=1264,1079,1634,1172 size=700x176
2026-12-03 11:52:25 UTC  CROP  P27 P27_c01.jpg scan_box=991,1187,1334,1267 size=700x163
2026-12-03 11:52:25 UTC  CROP  P28 P28_c01.jpg scan_box=250,1416,584,1516 size=700x210
2026-12-03 11:53:21 UTC  READINGS  places=22 letters=44 seen_sha256=7468bf6f152024a1ac27528143950be2abbfe00637076ae6d8ebf375c079dd74
2026-12-03 11:54:13 UTC  CROP  P14 P14_c02.jpg scan_box=819,527,1026,602 size=700x254
2026-12-03 11:54:13 UTC  CROP  P17 P17_c02.jpg scan_box=891,587,1308,676 size=700x149
2026-12-03 11:54:14 UTC  CROP  P06 P06_c02.jpg scan_box=1339,190,1536,274 size=700x298
2026-12-03 11:54:14 UTC  CROP  P27 P27_c02.jpg scan_box=1138,1194,1321,1258 size=700x245
2026-12-03 11:56:09 UTC  APPLY  places=22 changed=2 page_sha256=ee5fab45106feec73463a22d8f345fb6ae7a26a4f1976bd6679c92a05458acda answers_sha256=b54a31fa87ce94f2732949096a126ac4fb5503a25ad9964a0edf1f76e2c26787 unknown_commands=0
2026-12-03 11:56:09 UTC  DONE  all conditions hold
```
