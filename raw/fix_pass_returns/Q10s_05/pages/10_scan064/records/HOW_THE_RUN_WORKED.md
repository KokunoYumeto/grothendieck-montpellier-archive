# How the run worked: Q10s_05_10_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_05_10_064

Page: cote 10, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 15:55:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:50:11 UTC  PLACES  places=8 pictures=7 his=1 placed_by_map=20
2026-12-02 15:50:55 UTC  CROP  P01 P01_c01.jpg scan_box=804,190,1234,273 size=700x135
2026-12-02 15:50:55 UTC  CROP  P04 P04_c01.jpg scan_box=677,682,1255,759 size=700x93
2026-12-02 15:50:56 UTC  CROP  P04 P04_c02.jpg scan_box=783,753,1176,890 size=700x244
2026-12-02 15:50:56 UTC  CROP  P05 P05_c01.jpg scan_box=874,895,998,965 size=700x395
2026-12-02 15:50:56 UTC  CROP  P11 P11_c01.jpg scan_box=464,1328,584,1386 size=700x338
2026-12-02 15:50:56 UTC  CROP  P14 P14_c01.jpg scan_box=1139,1542,1253,1599 size=700x350
2026-12-02 15:50:56 UTC  CROP  P15 P15_c01.jpg scan_box=1457,1543,1626,1605 size=700x257
2026-12-02 15:50:56 UTC  CROP  P20 P20_c01.jpg scan_box=1437,1902,1652,1962 size=700x195
2026-12-02 15:50:57 UTC  CROP  P21 P21_c01.jpg scan_box=47,1694,538,1860 size=700x237 on=G06
2026-12-02 15:50:57 UTC  CROP  P21 P21_c02.jpg scan_box=42,1865,337,2039 size=700x413 on=G07
2026-12-02 15:51:53 UTC  CROP  P19 P19_c01.jpg scan_box=784,1612,1271,1814 size=700x290
2026-12-02 15:52:39 UTC  READINGS  places=8 letters=9 seen_sha256=eb5f95819c52c24c1eef40143c31121721e78e62b06a5eb93880795a38cc928d
2026-12-02 15:55:04 UTC  APPLY  places=8 changed=7 page_sha256=5fd6e03b126ee11a75c0ae3af05aec42ad915f78d2ae2387b15ccfc91eeb9f3a answers_sha256=297bba583e44ff7847708736374b441872d6ac504bf8fa639297b82d19884ade unknown_commands=0
2026-12-02 15:55:04 UTC  DONE  all conditions hold
```
