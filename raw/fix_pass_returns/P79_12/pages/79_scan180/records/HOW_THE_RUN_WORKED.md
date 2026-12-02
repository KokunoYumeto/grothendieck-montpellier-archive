# How the run worked: P79_12_79_180

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_12_79_180

Page: cote 79, scan 180. Written by tools/done.py from out/progress.log, 2026-12-02 08:45:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:43:29 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=18
2026-12-02 08:11:02 UTC  CROP  P01 P01_c01.jpg scan_box=915,146,1030,250 size=700x633
2026-12-02 08:11:02 UTC  CROP  P01 P01_c02.jpg scan_box=1274,141,1482,233 size=700x310
2026-12-02 08:11:02 UTC  CROP  P03 P03_c01.jpg scan_box=847,372,1060,489 size=700x385
2026-12-02 08:11:02 UTC  CROP  P03 P03_c02.jpg scan_box=1087,369,1207,477 size=700x630
2026-12-02 08:11:03 UTC  CROP  P03 P03_c03.jpg scan_box=1326,350,1515,482 size=700x489
2026-12-02 08:11:03 UTC  CROP  P04 P04_c01.jpg scan_box=974,707,1212,840 size=700x391
2026-12-02 08:11:03 UTC  CROP  P04 P04_c02.jpg scan_box=1262,699,1375,823 size=638x700
2026-12-02 08:11:03 UTC  CROP  P05 P05_c01.jpg scan_box=832,973,927,1052 size=700x582
2026-12-02 08:11:03 UTC  CROP  P06 P06_c01.jpg scan_box=1378,926,1486,1020 size=700x609
2026-12-02 08:11:03 UTC  CROP  P07 P07_c01.jpg scan_box=562,1155,712,1289 size=700x625
2026-12-02 08:11:04 UTC  CROP  P07 P07_c02.jpg scan_box=912,1155,1075,1269 size=700x490
2026-12-02 08:11:04 UTC  CROP  P09 P09_c01.jpg scan_box=1286,1243,1482,1382 size=700x496
2026-12-02 08:11:04 UTC  CROP  P10 P10_c01.jpg scan_box=1062,1366,1634,1478 size=700x137
2026-12-02 08:11:04 UTC  CROP  P11 P11_c01.jpg scan_box=624,1469,1316,1565 size=700x97
2026-12-02 08:11:04 UTC  CROP  P12 P12_c01.jpg scan_box=677,1758,924,1829 size=700x201
2026-12-02 08:11:04 UTC  CROP  P13 P13_c01.jpg scan_box=283,1958,652,2086 size=700x243
2026-12-02 08:11:05 UTC  CROP  P15 P15_c01.jpg scan_box=1284,1920,1449,1993 size=700x310
2026-12-02 08:11:05 UTC  CROP  P16 P16_c01.jpg scan_box=274,2083,377,2167 size=700x571
2026-12-02 08:11:05 UTC  CROP  P17 P17_c01.jpg scan_box=502,2137,869,2233 size=700x183
2026-12-02 08:11:05 UTC  CROP  P18 P18_c01.jpg scan_box=1215,2247,1498,2332 size=700x210
2026-12-02 08:12:17 UTC  READINGS  places=15 letters=30 seen_sha256=e2ff8162c916ddf9d28fdbb0406267701a81d3e5bfa483f929fa9de3d33c118c
2026-12-02 08:15:24 UTC  APPLY  places=15 changed=7 page_sha256=95bc813037f2d41c951f146cf016900bb7b3e7546a16d0f16f2fec947652ad6a answers_sha256=74eb554c9aebe3cbeabb5114b80c4879bc350768117a1f84fd559226d41beb65 unknown_commands=0
2026-12-02 08:15:25 UTC  DONE  all conditions hold
2026-12-02 08:38:48 UTC  DONE  all conditions hold
2026-12-02 08:41:55 UTC  APPLY  places=15 changed=7 page_sha256=6065ba6ef50c8e15be9a57949bc3c7774ebd65e15367a3d96110e672b1d2e41b answers_sha256=0f65694b0f5b95469042e7c77481290e730b81885dcab58806c8a2f6138348c9 unknown_commands=0
2026-12-02 08:41:55 UTC  DONE  all conditions hold
2026-12-02 08:43:52 UTC  APPLY  places=15 changed=7 page_sha256=6065ba6ef50c8e15be9a57949bc3c7774ebd65e15367a3d96110e672b1d2e41b answers_sha256=581e722b7dec96a36b82f63d3a04e71cb5ac2ec3f04c227611f884d5edfc9153 unknown_commands=0
2026-12-02 08:43:52 UTC  DONE  all conditions hold
2026-12-02 08:45:00 UTC  DONE  all conditions hold
```
