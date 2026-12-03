# How the run worked: Q64_28_64_096

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_28_64_096

Page: cote 64, scan 96. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:11 UTC.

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
| a letter | 2 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:01 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=19
2026-12-03 15:23:58 UTC  CROP  P01 P01_c01.jpg scan_box=1127,32,1324,129 size=700x345
2026-12-03 15:23:59 UTC  CROP  P08 P08_c01.jpg scan_box=1025,654,1129,750 size=700x646
2026-12-03 15:24:00 UTC  CROP  P09 P09_c01.jpg scan_box=1374,736,1611,858 size=700x360
2026-12-03 15:24:00 UTC  CROP  P11 P11_c01.jpg scan_box=371,1365,690,1461 size=700x211
2026-12-03 15:24:01 UTC  CROP  P13 P13_c01.jpg scan_box=486,1593,1374,1701 size=700x85
2026-12-03 15:24:01 UTC  CROP  P14 P14_c01.jpg scan_box=197,1726,597,1829 size=700x180
2026-12-03 15:24:01 UTC  CROP  P18 P18_c01.jpg scan_box=992,2029,1088,2099 size=700x510
2026-12-03 15:24:01 UTC  CROP  P19 P19_c01.jpg scan_box=1065,1967,1269,2085 size=700x405
2026-12-03 15:24:02 UTC  CROP  P20 P20_c01.jpg scan_box=383,2109,705,2204 size=700x207
2026-12-03 15:24:03 UTC  CROP  P20 P20_c02.jpg scan_box=704,2115,954,2211 size=700x269
2026-12-03 15:24:03 UTC  CROP  P22 P22_c01.jpg scan_box=20,1760,228,2053 size=497x700 on=G04
2026-12-03 15:24:56 UTC  CROP  P13 P13_c02.jpg scan_box=967,1591,1336,1684 size=700x176
2026-12-03 15:25:28 UTC  READINGS  places=10 letters=16 seen_sha256=adf664591f31794b22c2149f567d528d0b71d64581b18c38de69a37fa927088f
2026-12-03 15:26:29 UTC  CROP  P14 P14_c02.jpg scan_box=788,1681,1515,1787 size=700x102
2026-12-03 15:28:10 UTC  APPLY  places=10 changed=5 page_sha256=06910494e230ee439b748772a7bbaccca1886ba2492cc58cb1664b3484c6b825 answers_sha256=8a3eaa4c1c81b2c0c221805fcc099274e544a1e5f17f064b54e1345e3a23edfe unknown_commands=0
2026-12-03 15:28:11 UTC  DONE  all conditions hold
```
