# How the run worked: Q51_04_51_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q51_04_51_020

Page: cote 51, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:02:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:40 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=16
2026-12-02 11:41:21 UTC  CROP  P03 P03_c01.jpg scan_box=744,363,950,501 size=700x469
2026-12-02 11:41:21 UTC  CROP  P04 P04_c01.jpg scan_box=1371,421,1559,491 size=700x261
2026-12-02 11:41:21 UTC  CROP  P05 P05_c01.jpg scan_box=1153,604,1273,687 size=700x484
2026-12-02 11:41:21 UTC  CROP  P06 P06_c01.jpg scan_box=1392,802,1619,872 size=700x216
2026-12-02 11:41:22 UTC  CROP  P07 P07_c01.jpg scan_box=656,1125,763,1209 size=700x550
2026-12-02 11:41:22 UTC  CROP  P08 P08_c01.jpg scan_box=798,1224,920,1290 size=700x379
2026-12-02 11:41:22 UTC  CROP  P09 P09_c01.jpg scan_box=950,1385,1139,1468 size=700x307
2026-12-02 11:41:22 UTC  CROP  P10 P10_c01.jpg scan_box=534,1599,621,1685 size=700x692
2026-12-02 11:41:22 UTC  CROP  P11 P11_c01.jpg scan_box=464,1671,872,1755 size=700x144
2026-12-02 11:41:23 UTC  CROP  P12 P12_c01.jpg scan_box=641,1787,1124,1885 size=700x142
2026-12-02 11:41:23 UTC  CROP  P13 P13_c01.jpg scan_box=999,1874,1178,1920 size=700x180
2026-12-02 11:41:23 UTC  CROP  P14 P14_c01.jpg scan_box=499,1957,617,2028 size=700x421
2026-12-02 11:41:23 UTC  CROP  P15 P15_c01.jpg scan_box=1303,1936,1518,2003 size=700x218
2026-12-02 11:41:23 UTC  CROP  P16 P16_c01.jpg scan_box=613,2028,841,2108 size=700x246
2026-12-02 11:42:31 UTC  READINGS  places=14 letters=27 seen_sha256=2047e8d326040417bdb5dda00d779d6749c4596234d28711a4ecfca276f47f79
2026-12-02 11:43:08 UTC  CROP  P06 P06_c02.jpg scan_box=1313,808,1461,871 size=700x298
2026-12-02 11:43:09 UTC  CROP  P15 P15_c02.jpg scan_box=1152,1922,1329,2001 size=700x312
2026-12-02 11:44:00 UTC  APPLY  places=14 changed=2 page_sha256=7c2ac7afaeca25264f1e9fa2a8ab7eb91ab555521c8d9d478a7cf96f8ee2cfa3 answers_sha256=a68ab6b390ac3105d80a9b55736ea8680020e074e41d711d12c479c69d9923ef unknown_commands=0
2026-12-02 11:44:00 UTC  DONE  all conditions hold
2026-12-02 12:02:22 UTC  DONE  all conditions hold
```
