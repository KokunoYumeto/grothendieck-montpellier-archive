# How the run worked: Q157x5_98_157-5_523

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_98_157-5_523

Page: cote 157-5, scan 523. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:10 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=18
2026-12-03 15:42:28 UTC  CROP  P03 P03_c01.jpg scan_box=605,688,847,779 size=700x263
2026-12-03 15:42:28 UTC  CROP  P06 P06_c01.jpg scan_box=975,984,1187,1062 size=700x258
2026-12-03 15:42:28 UTC  CROP  P07 P07_c01.jpg scan_box=931,1018,1429,1105 size=700x122
2026-12-03 15:42:28 UTC  CROP  P08 P08_c01.jpg scan_box=1061,1072,1485,1189 size=700x193
2026-12-03 15:42:28 UTC  CROP  P09 P09_c01.jpg scan_box=360,1209,598,1307 size=700x288
2026-12-03 15:42:29 UTC  CROP  P16 P16_c01.jpg scan_box=600,1899,758,1984 size=700x377
2026-12-03 15:42:29 UTC  CROP  P18 P18_c01.jpg scan_box=902,2079,1214,2199 size=700x269
2026-12-03 15:42:29 UTC  CROP  P18 P18_c02.jpg scan_box=1285,2024,1672,2187 size=700x295
2026-12-03 15:42:30 UTC  CROP  P19 P19_c01.jpg scan_box=907,2023,1586,2114 size=700x94 on=G05
2026-12-03 15:42:30 UTC  CROP  P21 P21_c01.jpg scan_box=14,2014,376,2346 size=700x642 on=M01
2026-12-03 15:42:30 UTC  CROP  P22 P22_c01.jpg scan_box=1497,1673,1664,2022 size=335x700 on=G05
2026-12-03 15:42:30 UTC  CROP  X01 X01_c01.jpg scan_box=555,338,814,466 size=700x346 on=G02
2026-12-03 15:42:30 UTC  CROP  X02 X02_c01.jpg scan_box=291,1431,571,1533 size=700x255 on=G04
2026-12-03 15:42:31 UTC  CROP  X03 X03_c01.jpg scan_box=1251,1457,1510,1536 size=700x214 on=G04
2026-12-03 15:45:33 UTC  READINGS  places=10 letters=10 seen_sha256=37261ca72dcf00f76bd473ef53ec2611997db72bbb505a2e2ee2ab77edb98a5b
2026-12-03 15:48:41 UTC  CROP  P04 P04_c01.jpg scan_box=425,809,625,886 size=700x270 on=G03
2026-12-03 15:51:02 UTC  APPLY  places=10 changed=12 page_sha256=8701c789b8ef5fa9b2e955329d746fcce301125b0dc97e8a5cc77d0680c2507f answers_sha256=26392b134d42b1641ae12103ebca320a30760f3e2b5a817d71abd81fac078ffa unknown_commands=0
2026-12-03 15:51:02 UTC  DONE  all conditions hold
2026-12-03 16:07:10 UTC  DONE  all conditions hold
```
