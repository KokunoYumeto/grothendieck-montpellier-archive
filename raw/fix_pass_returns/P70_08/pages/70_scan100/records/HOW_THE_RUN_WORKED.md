# How the run worked: P70_08_70_100

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P70_08_70_100

Page: cote 70, scan 100. Written by tools/done.py from out/progress.log, 2026-12-02 08:21:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:05:31 UTC  PLACES  places=14 pictures=8 his=0 placed_by_map=13
2026-12-02 08:07:19 UTC  CROP  P01 P01_c01.jpg scan_box=480,25,860,116 size=700x168
2026-12-02 08:07:19 UTC  CROP  P02 P02_c01.jpg scan_box=370,111,675,182 size=700x163
2026-12-02 08:07:20 UTC  CROP  P03 P03_c01.jpg scan_box=158,211,329,512 size=398x700 on=G02
2026-12-02 08:07:20 UTC  CROP  P03 P03_c02.jpg scan_box=1161,216,1499,334 size=700x244 on=page.jpg
2026-12-02 08:07:20 UTC  CROP  P04 P04_c01.jpg scan_box=150,532,317,634 size=700x428
2026-12-02 08:07:20 UTC  CROP  P04 P04_c02.jpg scan_box=409,532,977,633 size=700x124
2026-12-02 08:07:20 UTC  CROP  P05 P05_c01.jpg scan_box=1044,655,1487,752 size=700x153
2026-12-02 08:07:20 UTC  CROP  P06 P06_c01.jpg scan_box=1137,741,1441,832 size=700x210
2026-12-02 08:07:21 UTC  CROP  P07 P07_c01.jpg scan_box=171,857,422,964 size=700x298
2026-12-02 08:07:21 UTC  CROP  P07 P07_c02.jpg scan_box=570,846,860,995 size=700x360
2026-12-02 08:07:21 UTC  CROP  P08 P08_c01.jpg scan_box=875,1024,1392,1163 size=700x188
2026-12-02 08:07:21 UTC  CROP  P09 P09_c01.jpg scan_box=117,1275,390,1400 size=700x321 on=page.jpg
2026-12-02 08:07:21 UTC  CROP  P09 P09_c02.jpg scan_box=550,1387,945,1470 size=700x147
2026-12-02 08:07:21 UTC  CROP  P10 P10_c01.jpg scan_box=113,1613,415,1727 size=700x264 on=page.jpg
2026-12-02 08:07:21 UTC  CROP  P10 P10_c02.jpg scan_box=761,1600,1291,1822 size=700x293
2026-12-02 08:07:22 UTC  CROP  P11 P11_c01.jpg scan_box=458,1841,824,1944 size=700x197
2026-12-02 08:07:22 UTC  CROP  P12 P12_c01.jpg scan_box=230,1936,684,2025 size=700x137
2026-12-02 08:07:22 UTC  CROP  P13 P13_c01.jpg scan_box=341,1991,830,2087 size=700x137
2026-12-02 08:07:22 UTC  CROP  P13 P13_c02.jpg scan_box=380,2085,901,2210 size=700x168
2026-12-02 08:07:22 UTC  CROP  P14 P14_c01.jpg scan_box=3,2076,125,2216 size=610x700 on=page.jpg
2026-12-02 08:09:29 UTC  READINGS  places=14 letters=25 seen_sha256=5839beca953983745565f6141f633202785035d2b779a8e0d2375471eccfa18e
2026-12-02 08:15:45 UTC  CROP  P08 P08_c02.jpg scan_box=1171,1039,1268,1104 size=700x469
2026-12-02 08:19:22 UTC  APPLY  places=14 changed=10 page_sha256=b8ccce0a9a949c4b167db58d135ad037187c4c7ce609a71325b1e46fbf987fdd answers_sha256=72a50fbefc52791f60b4cdb5abc841a4de66453c4aa97a657716c83ffee5d1c5 unknown_commands=0
2026-12-02 08:19:22 UTC  DONE  all conditions hold
2026-12-02 08:21:37 UTC  DONE  all conditions hold
```
