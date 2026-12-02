# How the run worked: Q134x2_25_134-2_107

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_25_134-2_107

Page: cote 134-2, scan 107. Written by tools/done.py from out/progress.log, 2026-12-02 13:27:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:01:23 UTC  PLACES  places=13 pictures=9 his=0 placed_by_map=54
2026-12-02 13:02:40 UTC  CROP  P04 P04_c01.jpg scan_box=1360,365,1503,416 size=700x250
2026-12-02 13:02:40 UTC  CROP  P09 P09_c01.jpg scan_box=879,522,967,587 size=700x517
2026-12-02 13:02:40 UTC  CROP  P11 P11_c01.jpg scan_box=1332,572,1412,627 size=700x481
2026-12-02 13:02:40 UTC  CROP  P19 P19_c01.jpg scan_box=1094,899,1153,956 size=700x676
2026-12-02 13:02:40 UTC  CROP  P35 P35_c01.jpg scan_box=567,1526,700,1585 size=700x311
2026-12-02 13:02:41 UTC  CROP  P36 P36_c01.jpg scan_box=710,1531,840,1582 size=700x275
2026-12-02 13:02:41 UTC  CROP  P43 P43_c01.jpg scan_box=500,1898,699,1962 size=700x225
2026-12-02 13:02:41 UTC  CROP  P44 P44_c01.jpg scan_box=736,1898,928,1965 size=700x244
2026-12-02 13:02:41 UTC  CROP  P47 P47_c01.jpg scan_box=405,2010,442,2113 size=251x700
2026-12-02 13:02:42 UTC  CROP  P48 P48_c01.jpg scan_box=556,2052,855,2122 size=700x164
2026-12-02 13:02:42 UTC  CROP  P48 P48_c02.jpg scan_box=867,2052,1102,2122 size=700x209
2026-12-02 13:02:42 UTC  CROP  P53 P53_c01.jpg scan_box=1079,2275,1146,2325 size=700x522
2026-12-02 13:02:42 UTC  CROP  P54 P54_c01.jpg scan_box=454,2323,582,2370 size=700x257
2026-12-02 13:02:42 UTC  CROP  P55 P55_c01.jpg scan_box=18,1382,193,1622 size=510x700 on=G06
2026-12-02 13:02:43 UTC  CROP  P16 P16_c01.jpg scan_box=1249,731,1400,791 size=700x278 on=G03
2026-12-02 13:02:43 UTC  CROP  P49 P49_c01.jpg scan_box=861,2112,1037,2176 size=700x255 on=G09
2026-12-02 13:03:52 UTC  CROP  P55 P55_c02.jpg scan_box=17,1503,175,1606 size=700x456 on=G06
2026-12-02 13:04:24 UTC  READINGS  places=13 letters=13 seen_sha256=2618c0bbdd36d6e4f0a0f61c2705375d5a784279ec8eb05d6a9053413e14aadf
2026-12-02 13:05:56 UTC  APPLY  places=13 changed=11 page_sha256=8314d0a51236582378142c811546ac9cb3087f9c1bc8c3b7eea75727abadb798 answers_sha256=5c5603d23b0716e85472381ebe78de4ee6ef8a74a688842e29b7f097fe438db5 unknown_commands=0
2026-12-02 13:05:56 UTC  DONE  all conditions hold
2026-12-02 13:27:01 UTC  DONE  all conditions hold
2026-12-02 13:27:36 UTC  DONE  all conditions hold
```
