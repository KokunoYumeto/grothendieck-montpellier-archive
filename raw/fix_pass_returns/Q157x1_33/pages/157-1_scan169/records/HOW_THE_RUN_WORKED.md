# How the run worked: Q157x1_33_157-1_169

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_33_157-1_169

Page: cote 157-1, scan 169. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:26:00 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=25
2026-12-03 15:26:43 UTC  CROP  P01 P01_c01.jpg scan_box=529,164,767,233 size=700x203
2026-12-03 15:26:43 UTC  CROP  P02 P02_c01.jpg scan_box=1221,196,1326,269 size=700x487
2026-12-03 15:26:43 UTC  CROP  P03 P03_c01.jpg scan_box=547,361,891,456 size=700x193
2026-12-03 15:26:44 UTC  CROP  P04 P04_c01.jpg scan_box=1021,348,1246,407 size=700x184
2026-12-03 15:26:44 UTC  CROP  P05 P05_c01.jpg scan_box=451,483,545,548 size=700x484
2026-12-03 15:26:44 UTC  CROP  P08 P08_c01.jpg scan_box=1131,1058,1287,1158 size=700x449
2026-12-03 15:26:45 UTC  CROP  P09 P09_c01.jpg scan_box=439,1185,763,1281 size=700x207
2026-12-03 15:26:45 UTC  CROP  P10 P10_c01.jpg scan_box=1413,1133,1620,1221 size=700x298
2026-12-03 15:26:45 UTC  CROP  P13 P13_c01.jpg scan_box=616,1402,1174,1559 size=700x197
2026-12-03 15:26:46 UTC  CROP  P14 P14_c01.jpg scan_box=299,1643,578,1758 size=700x289
2026-12-03 15:26:46 UTC  CROP  P17 P17_c01.jpg scan_box=594,1689,739,1800 size=700x536
2026-12-03 15:26:46 UTC  CROP  P19 P19_c01.jpg scan_box=823,1749,971,1832 size=700x393
2026-12-03 15:26:46 UTC  CROP  P21 P21_c01.jpg scan_box=1318,1730,1621,1862 size=700x305
2026-12-03 15:26:47 UTC  CROP  P22 P22_c01.jpg scan_box=1479,1886,1655,1968 size=700x326 on=G05
2026-12-03 15:26:47 UTC  CROP  P23 P23_c01.jpg scan_box=1473,2035,1624,2098 size=700x292
2026-12-03 15:26:47 UTC  CROP  P24 P24_c01.jpg scan_box=707,2152,1030,2232 size=700x173
2026-12-03 15:26:48 UTC  CROP  P25 P25_c01.jpg scan_box=1107,2101,1665,2198 size=700x122
2026-12-03 15:28:17 UTC  READINGS  places=17 letters=17 seen_sha256=b5f7d0ce799db1faefe84d2cd6c975a940332cbe476dafb1d63163ece1729056
2026-12-03 15:29:45 UTC  CROP  X01 X01_c01.jpg scan_box=349,513,425,557 size=700x405 on=G01
2026-12-03 15:29:45 UTC  CROP  X02 X02_c01.jpg scan_box=1199,1236,1299,1295 size=700x413 on=G03
2026-12-03 15:31:00 UTC  APPLY  places=17 changed=16 page_sha256=b8eb9e0e370513c5347908aa688a1c42541a905ccdc4153a9e6d73c5c19c00e8 answers_sha256=d25ffaf4670c3574d0272b6b9ab24a0bf9dde1e1dd178a9898f9d11d64ffb797 unknown_commands=0
2026-12-03 15:31:00 UTC  DONE  all conditions hold
```
