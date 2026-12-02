# How the run worked: P84_07_84_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P84_07_84_037

Page: cote 84, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 08:19:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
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
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:15:47 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=17
2026-12-02 08:16:33 UTC  CROP  P01 P01_c01.jpg scan_box=188,51,388,150 size=700x346
2026-12-02 08:16:33 UTC  CROP  P01 P01_c02.jpg scan_box=553,96,636,214 size=492x700
2026-12-02 08:16:33 UTC  CROP  P02 P02_c01.jpg scan_box=659,102,886,189 size=700x268
2026-12-02 08:16:33 UTC  CROP  P03 P03_c01.jpg scan_box=1212,253,1325,331 size=700x483
2026-12-02 08:16:33 UTC  CROP  P04 P04_c01.jpg scan_box=215,481,307,556 size=700x571
2026-12-02 08:16:33 UTC  CROP  P05 P05_c01.jpg scan_box=1028,367,1295,492 size=700x328
2026-12-02 08:16:34 UTC  CROP  P08 P08_c01.jpg scan_box=738,1018,962,1104 size=700x269
2026-12-02 08:16:34 UTC  CROP  P10 P10_c01.jpg scan_box=601,1247,763,1363 size=700x501
2026-12-02 08:16:34 UTC  CROP  P10 P10_c02.jpg scan_box=881,1225,1091,1313 size=700x293
2026-12-02 08:16:34 UTC  CROP  P13 P13_c01.jpg scan_box=987,1621,1132,1732 size=700x536
2026-12-02 08:16:34 UTC  CROP  P14 P14_c01.jpg scan_box=227,1889,358,1978 size=700x476
2026-12-02 08:16:34 UTC  CROP  P15 P15_c01.jpg scan_box=1388,1843,1468,1925 size=683x700
2026-12-02 08:16:34 UTC  CROP  P17 P17_c01.jpg scan_box=1213,2146,1532,2235 size=700x195
2026-12-02 08:16:35 UTC  CROP  P18 P18_c01.jpg scan_box=644,2253,889,2336 size=700x237
2026-12-02 08:16:35 UTC  CROP  P18 P18_c02.jpg scan_box=911,2234,1197,2324 size=700x220
2026-12-02 08:16:35 UTC  CROP  P19 P19_c01.jpg scan_box=7,87,370,657 size=446x700 on=page.jpg
2026-12-02 08:17:32 UTC  READINGS  places=13 letters=25 seen_sha256=915a83fe68887217e8cb480f2ef6e8066ace21c3395baf354d7fbbf777a6ccb9
2026-12-02 08:18:24 UTC  CROP  P17 P17_c02.jpg scan_box=1379,2162,1511,2224 size=700x329
2026-12-02 08:18:24 UTC  CROP  P18 P18_c03.jpg scan_box=736,2256,847,2326 size=700x441
2026-12-02 08:19:55 UTC  APPLY  places=13 changed=5 page_sha256=52cfc3feb17b5f957f8c9f33a6252f7adfd4ad2abdf96ea179de5302a28a6ce8 answers_sha256=82feba8cad50bb8e4c80bbe86111dca6e43baa4da029ca10bb60f10f692ce6b5 unknown_commands=0
2026-12-02 08:19:55 UTC  DONE  all conditions hold
```
