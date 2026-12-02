# How the run worked: Q142s_07_142_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_07_142_054

Page: cote 142, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:04:40 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=18
2026-12-02 16:22:30 UTC  CROP  P01 P01_c01.jpg scan_box=454,281,704,398 size=700x328
2026-12-02 16:22:30 UTC  CROP  P01 P01_c02.jpg scan_box=735,274,1327,394 size=700x142
2026-12-02 16:22:30 UTC  CROP  P02 P02_c01.jpg scan_box=759,671,942,765 size=700x360
2026-12-02 16:22:31 UTC  CROP  P09 P09_c01.jpg scan_box=700,1108,872,1213 size=700x427
2026-12-02 16:22:31 UTC  CROP  P10 P10_c01.jpg scan_box=581,1307,1064,1522 size=700x312
2026-12-02 16:22:31 UTC  CROP  P12 P12_c01.jpg scan_box=1252,1721,1448,1826 size=700x375
2026-12-02 16:22:31 UTC  CROP  P13 P13_c01.jpg scan_box=916,1843,1449,2040 size=700x259
2026-12-02 16:22:31 UTC  CROP  P15 P15_c01.jpg scan_box=910,2136,1544,2270 size=700x148
2026-12-02 16:22:31 UTC  CROP  P16 P16_c01.jpg scan_box=254,2214,848,2343 size=700x152
2026-12-02 16:22:32 UTC  CROP  P17 P17_c01.jpg scan_box=828,2239,1358,2343 size=700x137
2026-12-02 16:22:32 UTC  CROP  P18 P18_c01.jpg scan_box=1347,2250,1660,2343 size=700x208
2026-12-02 16:22:51 UTC  CROP  P16 P16_c02.jpg scan_box=464,2221,829,2346 size=700x240 on=G05
2026-12-02 16:23:37 UTC  READINGS  places=10 letters=12 seen_sha256=5dffa56237b2ccb6153d1e8326502fc8b138ea118e10073c488147c157630f87
2026-12-02 16:25:02 UTC  CROP  X01 X01_c01.jpg scan_box=597,1774,700,1837 size=700x428 on=G04
2026-12-02 16:27:00 UTC  APPLY  places=10 changed=4 page_sha256=309b992baa15234a79db26c475e9b886c9fb9fca4bf4bce0b5f876a7c5e0a826 answers_sha256=1960d279a822b549ab9ff05c8e20998e2b06df4d100b556e8218b3323c99ad7e unknown_commands=0
2026-12-02 16:27:01 UTC  DONE  all conditions hold
2026-12-02 16:27:55 UTC  DONE  all conditions hold
```
