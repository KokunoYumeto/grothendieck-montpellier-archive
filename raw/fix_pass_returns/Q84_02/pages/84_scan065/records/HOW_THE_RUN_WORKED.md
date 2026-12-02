# How the run worked: Q84_02_84_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_02_84_065

Page: cote 84, scan 65. Written by tools/done.py from out/progress.log, 2026-12-02 13:12:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:58 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=16
2026-12-02 12:46:46 UTC  CROP  P02 P02_c01.jpg scan_box=954,16,1281,68 size=700x111
2026-12-02 12:46:49 UTC  CROP  P03 P03_c01.jpg scan_box=429,148,626,231 size=700x295
2026-12-02 12:46:51 UTC  CROP  P03 P03_c02.jpg scan_box=1221,153,1676,239 size=700x132
2026-12-02 12:46:52 UTC  CROP  P04 P04_c01.jpg scan_box=216,253,530,350 size=700x216
2026-12-02 12:46:53 UTC  CROP  P06 P06_c01.jpg scan_box=1217,683,1664,786 size=700x161
2026-12-02 12:46:54 UTC  CROP  P07 P07_c01.jpg scan_box=190,786,697,987 size=700x278
2026-12-02 12:46:54 UTC  CROP  P08 P08_c01.jpg scan_box=175,996,374,1094 size=700x345
2026-12-02 12:46:55 UTC  CROP  P09 P09_c01.jpg scan_box=1355,1006,1636,1086 size=700x199
2026-12-02 12:46:55 UTC  CROP  P10 P10_c01.jpg scan_box=1299,1112,1607,1347 size=700x534
2026-12-02 12:46:56 UTC  CROP  P10 P10_c02.jpg scan_box=785,1166,1161,1342 size=700x328
2026-12-02 12:46:56 UTC  CROP  P11 P11_c01.jpg scan_box=977,1484,1589,1701 size=700x248
2026-12-02 12:46:57 UTC  CROP  P12 P12_c01.jpg scan_box=179,1885,796,2106 size=700x251
2026-12-02 12:46:57 UTC  CROP  P12 P12_c02.jpg scan_box=970,1921,1663,2058 size=700x138
2026-12-02 12:46:57 UTC  CROP  P15 P15_c01.jpg scan_box=420,2165,670,2318 size=700x428
2026-12-02 12:46:58 UTC  CROP  P16 P16_c01.jpg scan_box=814,2235,1262,2344 size=700x170
2026-12-02 12:49:15 UTC  READINGS  places=12 letters=24 seen_sha256=5548ecbc751740caca8c187f555c62a23e6a47f3bee42addfe53abba78c5ed4f
2026-12-02 12:53:13 UTC  APPLY  places=12 changed=10 page_sha256=aecd374f618d4659d76f63996832463a53cfdf485b1d6ca343feaa1a529f45e5 answers_sha256=079997bfe69e8e2b02c530c611c0cbfec3c066557b3526080d23a993f8bc2a1d unknown_commands=0
2026-12-02 12:53:13 UTC  DONE  all conditions hold
2026-12-02 13:06:12 UTC  DONE  all conditions hold
2026-12-02 13:12:42 UTC  DONE  all conditions hold
```
