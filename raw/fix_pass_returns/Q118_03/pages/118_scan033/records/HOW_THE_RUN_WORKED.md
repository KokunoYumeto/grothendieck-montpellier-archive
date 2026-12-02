# How the run worked: Q118_03_118_033

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_03_118_033

Page: cote 118, scan 33. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:01 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=30
2026-12-02 11:40:55 UTC  CROP  P01 P01_c01.jpg scan_box=301,138,695,208 size=700x124
2026-12-02 11:40:55 UTC  CROP  P02 P02_c01.jpg scan_box=1053,135,1181,212 size=700x421
2026-12-02 11:40:55 UTC  CROP  P04 P04_c01.jpg scan_box=507,201,598,277 size=700x585
2026-12-02 11:40:55 UTC  CROP  P05 P05_c01.jpg scan_box=805,182,1649,293 size=700x92
2026-12-02 11:40:56 UTC  CROP  P08 P08_c01.jpg scan_box=1281,308,1654,429 size=700x227
2026-12-02 11:40:56 UTC  CROP  P09 P09_c01.jpg scan_box=353,398,935,530 size=700x159
2026-12-02 11:40:56 UTC  CROP  P09 P09_c02.jpg scan_box=920,388,1391,530 size=700x211
2026-12-02 11:40:56 UTC  CROP  P10 P10_c01.jpg scan_box=1514,425,1669,513 size=700x397
2026-12-02 11:40:57 UTC  CROP  P11 P11_c01.jpg scan_box=209,521,372,624 size=700x442
2026-12-02 11:40:57 UTC  CROP  P16 P16_c01.jpg scan_box=538,721,671,810 size=700x468
2026-12-02 11:40:57 UTC  CROP  P17 P17_c01.jpg scan_box=921,723,1428,866 size=700x197
2026-12-02 11:40:57 UTC  CROP  P18 P18_c01.jpg scan_box=300,848,462,946 size=700x423
2026-12-02 11:40:57 UTC  CROP  P19 P19_c01.jpg scan_box=935,935,1377,1045 size=700x174
2026-12-02 11:40:58 UTC  CROP  P20 P20_c01.jpg scan_box=560,1171,999,1288 size=700x187
2026-12-02 11:40:58 UTC  CROP  P21 P21_c01.jpg scan_box=244,1297,497,1379 size=700x227
2026-12-02 11:40:58 UTC  CROP  P23 P23_c01.jpg scan_box=821,1501,1167,1676 size=700x354
2026-12-02 11:40:58 UTC  CROP  P23 P23_c02.jpg scan_box=1107,1554,1438,1806 size=700x533
2026-12-02 11:40:59 UTC  CROP  P24 P24_c01.jpg scan_box=979,1788,1131,1887 size=700x456
2026-12-02 11:40:59 UTC  CROP  P29 P29_c01.jpg scan_box=1236,1910,1537,2033 size=700x286
2026-12-02 11:40:59 UTC  CROP  P30 P30_c01.jpg scan_box=144,2004,753,2147 size=700x164
2026-12-02 11:40:59 UTC  CROP  P31 P31_c01.jpg scan_box=1047,2013,1463,2141 size=700x215
2026-12-02 11:40:59 UTC  CROP  P31 P31_c02.jpg scan_box=1477,2013,1725,2141 size=700x361
2026-12-02 11:41:00 UTC  CROP  P32 P32_c01.jpg scan_box=31,75,187,486 size=266x700
2026-12-02 11:41:00 UTC  CROP  P32 P32_c02.jpg scan_box=23,478,247,881 size=389x700
2026-12-02 11:41:41 UTC  CROP  P22 P22_c01.jpg scan_box=473,1508,835,1731 size=700x431
2026-12-02 11:42:24 UTC  READINGS  places=21 letters=39 seen_sha256=25aea58f712558c733ec702fc0d5fd245995d1bbf8359f78ffc5b7c274b83e5e
2026-12-02 11:44:37 UTC  CROP  P09 P09_c03.jpg scan_box=1197,394,1369,526 size=700x537
2026-12-02 11:46:20 UTC  APPLY  places=21 changed=10 page_sha256=e93140ba4138f2996d129c2c35930d2f61743eeaa8d1beaac00ee338ba0cbba1 answers_sha256=28994346a0b6476113d374f7ce44b85e13a11abf6209e98c629229d650ba6643 unknown_commands=0
2026-12-02 11:46:20 UTC  DONE  all conditions hold
2026-12-02 12:01:40 UTC  DONE  all conditions hold
```
