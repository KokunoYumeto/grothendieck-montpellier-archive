# How the run worked: Q128_04_128_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q128_04_128_018

Page: cote 128, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 19:17:42 UTC.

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
| a letter | 6 |
| mine | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:13:48 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=17
2026-12-02 19:14:39 UTC  CROP  P05 P05_c01.jpg scan_box=1241,718,1384,794 size=700x372
2026-12-02 19:14:39 UTC  CROP  P06 P06_c01.jpg scan_box=852,825,952,906 size=700x567
2026-12-02 19:14:39 UTC  CROP  P07 P07_c01.jpg scan_box=1475,920,1597,1010 size=700x516
2026-12-02 19:14:40 UTC  CROP  P08 P08_c01.jpg scan_box=612,1162,693,1303 size=402x700
2026-12-02 19:14:40 UTC  CROP  P08 P08_c02.jpg scan_box=781,1150,1044,1237 size=700x232
2026-12-02 19:14:40 UTC  CROP  P09 P09_c01.jpg scan_box=1324,1248,1489,1316 size=700x288 on=G03
2026-12-02 19:14:40 UTC  CROP  P10 P10_c01.jpg scan_box=363,1388,459,1456 size=700x496 on=G03
2026-12-02 19:14:41 UTC  CROP  P11 P11_c01.jpg scan_box=1216,1343,1553,1427 size=700x174
2026-12-02 19:14:41 UTC  CROP  P14 P14_c01.jpg scan_box=1469,1439,1643,1530 size=700x366
2026-12-02 19:14:41 UTC  CROP  P18 P18_c01.jpg scan_box=53,970,302,1326 size=490x700 on=page.jpg
2026-12-02 19:14:41 UTC  CROP  P19 P19_c01.jpg scan_box=22,2059,115,2148 size=700x670 on=page.jpg
2026-12-02 19:14:41 UTC  CROP  P01 P01_c01.jpg scan_box=477,86,889,155 size=700x117 on=G01
2026-12-02 19:15:33 UTC  READINGS  places=10 letters=19 seen_sha256=f81b80289144297383b092b1babbac2691122c79a966350ee52f3329bb6f3a97
2026-12-02 19:16:51 UTC  CROP  P18 P18_c02.jpg scan_box=64,1035,229,1165 size=700x552 on=page.jpg
2026-12-02 19:17:42 UTC  APPLY  places=10 changed=4 page_sha256=5c8d7ab74452aee03be217549c2c0867a158234100aa6d6aae4203b9fc7c20e6 answers_sha256=091ad59637b520440b24fb50f5546deb4daea5925969ac28822eb55efad6f50b unknown_commands=0
2026-12-02 19:17:42 UTC  DONE  all conditions hold
```
