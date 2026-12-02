# How the run worked: Q138_01_138_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_01_138_005

Page: cote 138, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 13:21:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:41 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=18
2026-12-02 12:22:51 UTC  CROP  P01 P01_c01.jpg scan_box=722,121,1007,219 size=700x241
2026-12-02 12:22:51 UTC  CROP  P02 P02_c01.jpg scan_box=149,307,504,520 size=700x420
2026-12-02 12:22:51 UTC  CROP  P03 P03_c01.jpg scan_box=321,734,479,829 size=700x421 on=G03
2026-12-02 12:22:51 UTC  CROP  P04 P04_c01.jpg scan_box=753,736,1051,836 size=700x235 on=G03
2026-12-02 12:22:52 UTC  CROP  P05 P05_c01.jpg scan_box=169,830,534,952 size=700x234 on=G03
2026-12-02 12:22:52 UTC  CROP  P06 P06_c01.jpg scan_box=1419,851,1551,974 size=700x652 on=G03
2026-12-02 12:22:52 UTC  CROP  P07 P07_c01.jpg scan_box=196,957,273,1097 size=385x700 on=G03
2026-12-02 12:22:52 UTC  CROP  P08 P08_c01.jpg scan_box=362,1040,1016,1323 size=700x303 on=page.jpg
2026-12-02 12:22:52 UTC  CROP  P08 P08_c02.jpg scan_box=713,1167,992,1295 size=700x321 on=page.jpg
2026-12-02 12:22:53 UTC  CROP  P09 P09_c01.jpg scan_box=918,1315,1056,1384 size=700x350 on=G04
2026-12-02 12:22:53 UTC  CROP  P10 P10_c01.jpg scan_box=1323,1291,1541,1390 size=700x318 on=G04
2026-12-02 12:22:53 UTC  CROP  P11 P11_c01.jpg scan_box=516,1535,1127,1699 size=700x188 on=G04
2026-12-02 12:22:53 UTC  CROP  P12 P12_c01.jpg scan_box=796,1795,999,1910 size=700x397
2026-12-02 12:22:53 UTC  CROP  P13 P13_c01.jpg scan_box=191,1955,478,2038 size=700x202
2026-12-02 12:22:54 UTC  CROP  P14 P14_c01.jpg scan_box=630,1911,957,2025 size=700x244
2026-12-02 12:22:54 UTC  CROP  P15 P15_c01.jpg scan_box=1149,1935,1572,2032 size=700x161
2026-12-02 12:22:54 UTC  CROP  P17 P17_c01.jpg scan_box=1490,2084,1574,2136 size=700x433
2026-12-02 12:25:03 UTC  READINGS  places=16 letters=32 seen_sha256=0d936918d96af2fc5f517fcf8c76524350ec3143fb082d8610b7bdb614988849
2026-12-02 12:27:02 UTC  CROP  P07 P07_c02.jpg scan_box=1412,831,1641,974 size=700x437 on=G03
2026-12-02 12:27:02 UTC  CROP  X01 X01_c01.jpg scan_box=1141,226,1619,374 size=700x217 on=G01
2026-12-02 12:27:03 UTC  CROP  X01 X01_c02.jpg scan_box=1140,355,1617,499 size=700x211 on=G01
2026-12-02 12:29:55 UTC  APPLY  places=16 changed=10 page_sha256=0d223af1345a757d95b396b35a0374fc058419a6c8bcf2fe8ed7498acd8e5136 answers_sha256=35c2ac9ff08044c26759a4c3122ff2ab44e88455c035321cfc74b6ee420e6c82 unknown_commands=0
2026-12-02 12:29:55 UTC  DONE  all conditions hold
2026-12-02 13:21:36 UTC  DONE  all conditions hold
```
