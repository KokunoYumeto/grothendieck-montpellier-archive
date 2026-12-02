# How the run worked: Q158_02_158_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_02_158_010

Page: cote 158, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:51:43 UTC  PLACES  places=16 pictures=3 his=0 placed_by_map=24
2026-12-02 11:53:06 UTC  CROP  P02 P02_c01.jpg scan_box=1556,203,1670,343 size=570x700 on=G01
2026-12-02 11:53:06 UTC  CROP  P02 P02_c02.jpg scan_box=187,330,375,485 size=700x577 on=G01
2026-12-02 11:53:06 UTC  CROP  P05 P05_c01.jpg scan_box=905,530,1040,659 size=700x669 on=G01
2026-12-02 11:53:06 UTC  CROP  P06 P06_c01.jpg scan_box=1057,532,1314,671 size=700x379 on=G01
2026-12-02 11:53:07 UTC  CROP  P07 P07_c01.jpg scan_box=1180,618,1363,720 size=700x390 on=G02
2026-12-02 11:53:07 UTC  CROP  P10 P10_c01.jpg scan_box=1358,1147,1657,1247 size=700x234 on=G02
2026-12-02 11:53:07 UTC  CROP  P11 P11_c01.jpg scan_box=620,1276,843,1397 size=700x380 on=G02
2026-12-02 11:53:07 UTC  CROP  P12 P12_c01.jpg scan_box=997,1380,1085,1454 size=700x589 on=G03
2026-12-02 11:53:07 UTC  CROP  P12 P12_c02.jpg scan_box=1156,1363,1293,1447 size=700x429 on=G03
2026-12-02 11:53:08 UTC  CROP  P13 P13_c01.jpg scan_box=225,1464,758,1664 size=700x263 on=G03
2026-12-02 11:53:08 UTC  CROP  P14 P14_c01.jpg scan_box=762,1472,1342,1603 size=700x158 on=G03
2026-12-02 11:53:08 UTC  CROP  P19 P19_c01.jpg scan_box=714,1821,1031,1930 size=700x241 on=G03
2026-12-02 11:53:08 UTC  CROP  P19 P19_c02.jpg scan_box=1041,1788,1420,1903 size=700x212 on=G03
2026-12-02 11:53:08 UTC  CROP  P21 P21_c01.jpg scan_box=676,2026,894,2137 size=700x356 on=G03
2026-12-02 11:53:08 UTC  CROP  P22 P22_c01.jpg scan_box=1134,2021,1345,2093 size=700x239 on=G03
2026-12-02 11:54:20 UTC  READINGS  places=16 letters=32 seen_sha256=00d4e3c17b0a1a0ab16e13ff6beabe71ede44638380fdfe766cd363ca9599bff
2026-12-02 11:56:32 UTC  CROP  P22 P22_c02.jpg scan_box=1175,1154,1374,1247 size=700x327 on=G02
2026-12-02 11:56:32 UTC  CROP  P17 P17_c01.jpg scan_box=429,1770,595,1876 size=700x447 on=G03
2026-12-02 11:56:32 UTC  CROP  P18 P18_c01.jpg scan_box=637,1753,823,1854 size=700x380 on=G03
2026-12-02 11:57:55 UTC  APPLY  places=16 changed=7 page_sha256=aa12ac6aba8f23e35c44c36da2195dd6d1a09852e454d8bbd479b426590cdf4d answers_sha256=2753540cfa6b46a564ac7423164c5ee353284d525e8f3e6062c469f5e5c1255b unknown_commands=0
2026-12-02 11:57:55 UTC  DONE  all conditions hold
2026-12-02 12:15:34 UTC  DONE  all conditions hold
```
