# How the run worked: Q105_06_105_048

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_06_105_048

Page: cote 105, scan 48. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:17 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=14
2026-12-02 08:34:53 UTC  CROP  P01 P01_c01.jpg scan_box=334,94,391,144 size=700x614
2026-12-02 08:34:53 UTC  CROP  P03 P03_c01.jpg scan_box=672,237,900,325 size=700x270
2026-12-02 08:34:53 UTC  CROP  P06 P06_c01.jpg scan_box=594,563,739,640 size=700x372
2026-12-02 08:34:53 UTC  CROP  P07 P07_c01.jpg scan_box=736,711,1128,810 size=700x177
2026-12-02 08:34:54 UTC  CROP  P08 P08_c01.jpg scan_box=1220,847,1392,931 size=700x342
2026-12-02 08:34:54 UTC  CROP  P09 P09_c01.jpg scan_box=387,1071,938,1321 size=700x318 on=page.jpg
2026-12-02 08:34:54 UTC  CROP  P09 P09_c02.jpg scan_box=553,1340,801,1545 size=700x579
2026-12-02 08:34:54 UTC  CROP  P10 P10_c01.jpg scan_box=526,1749,791,1828 size=700x209
2026-12-02 08:34:54 UTC  CROP  P11 P11_c01.jpg scan_box=509,1876,607,1971 size=700x679
2026-12-02 08:34:55 UTC  CROP  P12 P12_c01.jpg scan_box=889,1819,1124,2031 size=700x631
2026-12-02 08:34:55 UTC  CROP  P14 P14_c01.jpg scan_box=1300,2084,1364,2194 size=407x700
2026-12-02 08:34:55 UTC  CROP  P15 P15_c01.jpg scan_box=68,2147,164,2212 size=700x474 on=G04
2026-12-02 08:36:43 UTC  READINGS  places=11 letters=22 seen_sha256=d14bf43bf5cac54631cd9fddbdd643b9811b080733791c1b9fd574d36dcdb7ae
2026-12-02 08:37:41 UTC  CROP  P15 P15_c02.jpg scan_box=1009,1216,1438,1411 size=700x318 on=G03
2026-12-02 08:37:42 UTC  CROP  P06 P06_c02.jpg scan_box=829,496,936,571 size=700x491
2026-12-02 08:40:57 UTC  APPLY  places=11 changed=6 page_sha256=9d296c1448962a3e064efdf3f6fb6d146b5a517d5def136a23f7010e6a6ad543 answers_sha256=8a1dbfe668dac371a714549a649002a29f277fa2d4a84a1acb210f48933391d0 unknown_commands=0
2026-12-02 08:40:57 UTC  DONE  all conditions hold
2026-12-02 09:32:07 UTC  DONE  all conditions hold
```
