# How the run worked: Q23_04_23_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_04_23_036

Page: cote 23, scan 36. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:17:31 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=14
2026-12-02 09:18:03 UTC  CROP  P01 P01_c01.jpg scan_box=1403,50,1569,158 size=700x455
2026-12-02 09:18:03 UTC  CROP  P03 P03_c01.jpg scan_box=218,117,487,220 size=700x268
2026-12-02 09:18:03 UTC  CROP  P04 P04_c01.jpg scan_box=448,145,780,236 size=700x192
2026-12-02 09:18:03 UTC  CROP  P04 P04_c02.jpg scan_box=758,146,1042,234 size=700x217
2026-12-02 09:18:03 UTC  CROP  P05 P05_c01.jpg scan_box=1033,160,1515,242 size=700x119
2026-12-02 09:18:04 UTC  CROP  P07 P07_c01.jpg scan_box=1155,247,1510,320 size=700x144
2026-12-02 09:18:04 UTC  CROP  P10 P10_c01.jpg scan_box=1064,357,1185,426 size=700x399
2026-12-02 09:18:04 UTC  CROP  P12 P12_c01.jpg scan_box=373,443,589,523 size=700x259
2026-12-02 09:18:04 UTC  CROP  P13 P13_c01.jpg scan_box=672,438,831,506 size=700x299
2026-12-02 09:18:04 UTC  CROP  P14 P14_c01.jpg scan_box=835,628,961,688 size=700x333
2026-12-02 09:18:49 UTC  READINGS  places=10 letters=20 seen_sha256=682ac2b9b17d0be63eaa97ded20c800063a1bed325efc4c3f89aaf4bc5c71f07
2026-12-02 09:19:28 UTC  CROP  P10 P10_c02.jpg scan_box=930,693,1099,795 size=700x422 on=page.jpg
2026-12-02 09:20:09 UTC  APPLY  places=10 changed=4 page_sha256=9aad2d4a94f36ebd060f6d0a5f04180fd9ec5e5452ee0c7d7be5a594cbdddfe8 answers_sha256=de3b5ad26d5f97c0c31a90a8e280cbefda8ccddb467e76eabeb2385bb2e62f60 unknown_commands=0
2026-12-02 09:20:09 UTC  DONE  all conditions hold
2026-12-02 09:47:14 UTC  DONE  all conditions hold
```
