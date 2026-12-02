# How the run worked: Q56_02_56_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q56_02_56_023

Page: cote 56, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:07:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:21:44 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=18
2026-12-02 12:24:45 UTC  CROP  P01 P01_c01.jpg scan_box=1019,1948,1161,1990 size=700x207 on=page.jpg
2026-12-02 12:24:45 UTC  CROP  P02 P02_c01.jpg scan_box=1031,1809,1119,1846 size=700x294 on=G05
2026-12-02 12:24:46 UTC  CROP  P03 P03_c01.jpg scan_box=1344,1720,1432,1778 size=700x461 on=G05
2026-12-02 12:24:46 UTC  CROP  P04 P04_c01.jpg scan_box=871,1722,1121,1780 size=700x162 on=G05
2026-12-02 12:24:46 UTC  CROP  P05 P05_c01.jpg scan_box=520,1722,689,1782 size=700x249 on=G05
2026-12-02 12:24:47 UTC  CROP  P06 P06_c01.jpg scan_box=1342,1652,1430,1708 size=700x445 on=G05
2026-12-02 12:24:47 UTC  CROP  P07 P07_c01.jpg scan_box=147,1581,240,1638 size=700x429 on=G04
2026-12-02 12:24:47 UTC  CROP  P08 P08_c01.jpg scan_box=1197,1518,1338,1586 size=700x338 on=G04
2026-12-02 12:24:47 UTC  CROP  P09 P09_c01.jpg scan_box=20,1143,476,1197 size=700x83 on=G03
2026-12-02 12:24:48 UTC  CROP  P10 P10_c01.jpg scan_box=1230,1080,1277,1127 size=700x700 on=G03
2026-12-02 12:24:48 UTC  CROP  P11 P11_c01.jpg scan_box=975,1007,1030,1056 size=700x624 on=G03
2026-12-02 12:24:48 UTC  CROP  P12 P12_c01.jpg scan_box=225,1006,344,1054 size=700x282 on=G03
2026-12-02 12:24:48 UTC  CROP  P13 P13_c01.jpg scan_box=677,941,869,987 size=700x168 on=G03
2026-12-02 12:24:49 UTC  CROP  P14 P14_c01.jpg scan_box=431,735,756,835 size=700x215 on=page.jpg
2026-12-02 12:24:49 UTC  CROP  P15 P15_c01.jpg scan_box=854,534,1045,594 size=700x220 on=G02
2026-12-02 12:24:49 UTC  CROP  P16 P16_c01.jpg scan_box=501,393,560,452 size=700x700 on=G02
2026-12-02 12:24:50 UTC  CROP  P17 P17_c01.jpg scan_box=228,321,717,392 size=700x102 on=G02
2026-12-02 12:24:50 UTC  CROP  P18 P18_c01.jpg scan_box=187,250,369,314 size=700x246 on=G02
2026-12-02 12:27:14 UTC  READINGS  places=18 letters=36 seen_sha256=f8a1f3bb5b2aad9ce911dd947f1553c6c80f134cd4f81a3e58194d4bbf99b9b6
2026-12-02 12:28:20 UTC  CROP  X01 X01_c01.jpg scan_box=1049,1220,1200,1271 size=700x236 on=G03
2026-12-02 12:28:20 UTC  CROP  X02 X02_c01.jpg scan_box=129,1525,451,1571 size=700x100 on=G04
2026-12-02 12:30:14 UTC  APPLY  places=18 changed=4 page_sha256=824c60cd11df0d1bacb59961cdb380a6c794f8e5c7b74de64903555f2151b3e0 answers_sha256=9daebe6268ff121da7106281b88a8db587926164a0edc7837f535a83b75533aa unknown_commands=0
2026-12-02 12:30:14 UTC  DONE  all conditions hold
2026-12-02 13:07:12 UTC  DONE  all conditions hold
```
