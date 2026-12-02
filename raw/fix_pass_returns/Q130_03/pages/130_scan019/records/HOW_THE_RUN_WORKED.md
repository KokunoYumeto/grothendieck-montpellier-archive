# How the run worked: Q130_03_130_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_03_130_019

Page: cote 130, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 12:52:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:26:32 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=15
2026-12-02 12:27:44 UTC  CROP  P01 P01_c01.jpg scan_box=363,61,457,125 size=700x477
2026-12-02 12:27:44 UTC  CROP  P02 P02_c01.jpg scan_box=437,250,591,338 size=700x400
2026-12-02 12:27:44 UTC  CROP  P02 P02_c02.jpg scan_box=398,452,897,615 size=700x229
2026-12-02 12:27:45 UTC  CROP  P03 P03_c01.jpg scan_box=353,929,668,1017 size=700x196
2026-12-02 12:27:45 UTC  CROP  P04 P04_c01.jpg scan_box=673,1205,979,1278 size=700x167
2026-12-02 12:27:45 UTC  CROP  P05 P05_c01.jpg scan_box=1205,1256,1296,1325 size=700x531
2026-12-02 12:27:46 UTC  CROP  P08 P08_c01.jpg scan_box=1027,1448,1234,1553 size=700x355
2026-12-02 12:27:46 UTC  CROP  P09 P09_c01.jpg scan_box=403,1572,951,1658 size=700x110
2026-12-02 12:28:23 UTC  CROP  P10 P10_c01.jpg scan_box=1210,1539,1627,1672 size=700x223
2026-12-02 12:28:23 UTC  CROP  P11 P11_c01.jpg scan_box=304,1704,437,1782 size=700x411
2026-12-02 12:28:24 UTC  CROP  P12 P12_c01.jpg scan_box=864,1687,1135,1799 size=700x289
2026-12-02 12:28:24 UTC  CROP  P13 P13_c01.jpg scan_box=797,1796,1335,1905 size=700x142
2026-12-02 12:28:24 UTC  CROP  P14 P14_c01.jpg scan_box=1398,1796,1602,1902 size=700x364
2026-12-02 12:28:24 UTC  CROP  P15 P15_c01.jpg scan_box=490,1993,746,2076 size=700x227
2026-12-02 12:28:25 UTC  CROP  P15 P15_c02.jpg scan_box=1170,1983,1665,2107 size=700x175
2026-12-02 12:28:25 UTC  CROP  P16 P16_c01.jpg scan_box=21,1319,111,1821 size=125x700 on=G04
2026-12-02 12:29:41 UTC  READINGS  places=14 letters=28 seen_sha256=4c1ac9860b630f5d49418d42a4563a8e47c7f12c8527012ba3d47d4ab6d01219
2026-12-02 12:30:45 UTC  CROP  P15 P15_c03.jpg scan_box=1567,1970,1679,2129 size=493x700
2026-12-02 12:32:12 UTC  APPLY  places=14 changed=7 page_sha256=77c1e41717b7c6b855ae578731960db8d840ad7344ac56c4010a3a9514e17a89 answers_sha256=a65f056ed0fe1aa114cd164996281ebae4dde933b190d676a7ca1b05b9bc299b unknown_commands=0
2026-12-02 12:32:12 UTC  DONE  all conditions hold
2026-12-02 12:52:11 UTC  DONE  all conditions hold
```
