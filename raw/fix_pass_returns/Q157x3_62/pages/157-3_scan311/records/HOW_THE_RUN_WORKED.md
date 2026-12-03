# How the run worked: Q157x3_62_157-3_311

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_62_157-3_311

Page: cote 157-3, scan 311. Written by tools/done.py from out/progress.log, 2026-12-03 16:38:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:26:06 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=16
2026-12-03 16:28:22 UTC  CROP  P03 P03_c01.jpg scan_box=610,198,916,265 size=700x153
2026-12-03 16:28:22 UTC  CROP  P05 P05_c01.jpg scan_box=883,345,951,418 size=652x700
2026-12-03 16:28:22 UTC  CROP  P10 P10_c01.jpg scan_box=702,1459,957,1641 size=700x500
2026-12-03 16:28:23 UTC  CROP  P10 P10_c02.jpg scan_box=1345,1419,1606,1581 size=700x434
2026-12-03 16:28:23 UTC  CROP  P10 P10_c03.jpg scan_box=1016,1456,1248,1564 size=700x326
2026-12-03 16:28:23 UTC  CROP  P11 P11_c01.jpg scan_box=1291,1627,1504,1720 size=700x306
2026-12-03 16:28:23 UTC  CROP  P12 P12_c01.jpg scan_box=651,1876,785,1966 size=700x470
2026-12-03 16:28:24 UTC  CROP  P12 P12_c02.jpg scan_box=931,1825,1256,1924 size=700x213
2026-12-03 16:28:24 UTC  CROP  P13 P13_c01.jpg scan_box=1370,1960,1545,2021 size=700x244
2026-12-03 16:28:24 UTC  CROP  P14 P14_c01.jpg scan_box=660,2119,751,2198 size=700x608
2026-12-03 16:28:24 UTC  CROP  P14 P14_c02.jpg scan_box=985,2046,1473,2137 size=700x131
2026-12-03 16:28:24 UTC  CROP  P15 P15_c01.jpg scan_box=679,2219,813,2276 size=700x298
2026-12-03 16:28:24 UTC  CROP  P16 P16_c01.jpg scan_box=1061,2175,1317,2256 size=700x221
2026-12-03 16:30:24 UTC  CROP  P03 P03_c02.jpg scan_box=740,198,805,267 size=659x700
2026-12-03 16:30:24 UTC  CROP  P10 P10_c04.jpg scan_box=1368,1502,1449,1571 size=700x596
2026-12-03 16:31:38 UTC  READINGS  places=9 letters=9 seen_sha256=74e2ce3074d483ec3183a00d2766fa54a97baeb522cd50f06f97c058319902bb
2026-12-03 16:35:58 UTC  APPLY  places=9 changed=8 page_sha256=a413e9b341717657550f9fee576a5c874fcd65f9dd7e72c38edba9b35d11d786 answers_sha256=8b697b78bf0645691ce3801ba47da8dfe65f19c182eb3814f75fc8ec5368333b unknown_commands=0
2026-12-03 16:35:58 UTC  DONE  all conditions hold
2026-12-03 16:37:41 UTC  APPLY  places=9 changed=8 page_sha256=a413e9b341717657550f9fee576a5c874fcd65f9dd7e72c38edba9b35d11d786 answers_sha256=a89530380a19f20e43af62ea95daee5f7b95ef3cb718b18e08843850e48f093d unknown_commands=0
2026-12-03 16:37:41 UTC  DONE  all conditions hold
2026-12-03 16:38:04 UTC  DONE  all conditions hold
```
