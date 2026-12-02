# How the run worked: Q100_03_100_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q100_03_100_009

Page: cote 100, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 13:16:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:36:39 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=24
2026-12-02 12:37:32 UTC  CROP  P01 P01_c01.jpg scan_box=785,57,1372,259 size=700x241
2026-12-02 12:37:32 UTC  CROP  P04 P04_c01.jpg scan_box=589,697,975,818 size=700x219
2026-12-02 12:37:33 UTC  CROP  P06 P06_c01.jpg scan_box=871,998,1120,1102 size=700x292
2026-12-02 12:37:33 UTC  CROP  P13 P13_c01.jpg scan_box=324,1602,1263,1753 size=700x113
2026-12-02 12:37:33 UTC  CROP  P18 P18_c01.jpg scan_box=644,1857,1033,1964 size=700x193
2026-12-02 12:37:33 UTC  CROP  P21 P21_c01.jpg scan_box=1016,1947,1303,2026 size=700x193
2026-12-02 12:37:33 UTC  CROP  P25 P25_c01.jpg scan_box=179,515,243,603 size=509x700 on=G02
2026-12-02 12:37:34 UTC  CROP  P26 P26_c01.jpg scan_box=42,1873,319,2073 size=700x505 on=G04
2026-12-02 12:37:34 UTC  CROP  P28 P28_c01.jpg scan_box=1174,1853,1612,1970 size=700x187 on=G04
2026-12-02 12:39:38 UTC  CROP  P13 P13_c02.jpg scan_box=762,1624,845,1710 size=676x700
2026-12-02 12:39:39 UTC  CROP  P25 P25_c02.jpg scan_box=1078,539,1611,768 size=700x301 on=G02
2026-12-02 12:39:39 UTC  CROP  P26 P26_c02.jpg scan_box=230,1891,323,2065 size=374x700 on=G04
2026-12-02 12:39:39 UTC  CROP  P20 P20_c01.jpg scan_box=441,1957,712,2042 size=700x220
2026-12-02 12:39:41 UTC  READINGS  places=13 letters=23 seen_sha256=8d1a5210cd5b8b1503e779be8acea26ec5be1bbc2296be8b15b46f5a9b02fec2
2026-12-02 12:42:59 UTC  CROP  P06 P06_c02.jpg scan_box=1441,1713,1659,1808 size=700x305 on=G04
2026-12-02 12:42:59 UTC  CROP  P26 P26_c03.jpg scan_box=1083,600,1337,662 size=700x171 on=G02
2026-12-02 12:43:00 UTC  CROP  P28 P28_c02.jpg scan_box=195,1867,337,2074 size=480x700 on=G04
2026-12-02 12:43:00 UTC  CROP  X01 X01_c01.jpg scan_box=781,1845,904,1948 size=700x586 on=G04
2026-12-02 12:45:38 UTC  APPLY  places=13 changed=4 page_sha256=9dcf46fd5bef056b5ecac9d877000fa8ec07cd20e32d3c061bf77fb6dbe15e6e answers_sha256=2051bf91c8baee606b3dbd937a755776e1dc954fbae23b424a37b302e7ac6f66 unknown_commands=0
2026-12-02 12:45:38 UTC  DONE  all conditions hold
2026-12-02 13:13:26 UTC  APPLY  places=13 changed=4 page_sha256=9dcf46fd5bef056b5ecac9d877000fa8ec07cd20e32d3c061bf77fb6dbe15e6e answers_sha256=4203c68512c75f9de2806fe2eeebbe6f9654c7083381d7d375ff0a7675853fd8 unknown_commands=0
2026-12-02 13:13:26 UTC  DONE  all conditions hold
2026-12-02 13:16:18 UTC  DONE  all conditions hold
```
