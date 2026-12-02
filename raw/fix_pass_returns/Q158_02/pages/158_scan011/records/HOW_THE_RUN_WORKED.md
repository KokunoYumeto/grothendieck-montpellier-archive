# How the run worked: Q158_02_158_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_02_158_011

Page: cote 158, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 21 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:57:56 UTC  PLACES  places=27 pictures=5 his=0 placed_by_map=35
2026-12-02 11:59:52 UTC  CROP  P01 P01_c01.jpg scan_box=682,224,817,302 size=700x404 on=G01
2026-12-02 11:59:52 UTC  CROP  P03 P03_c01.jpg scan_box=1175,314,1322,404 size=700x429 on=G01
2026-12-02 11:59:52 UTC  CROP  P04 P04_c01.jpg scan_box=347,428,638,553 size=700x301 on=G01
2026-12-02 11:59:52 UTC  CROP  P05 P05_c01.jpg scan_box=931,422,1071,518 size=700x480 on=G01
2026-12-02 11:59:53 UTC  CROP  P06 P06_c01.jpg scan_box=567,545,712,659 size=700x550 on=G01
2026-12-02 11:59:53 UTC  CROP  P07 P07_c01.jpg scan_box=727,550,784,660 size=363x700 on=G01
2026-12-02 11:59:53 UTC  CROP  P08 P08_c01.jpg scan_box=1477,514,1681,683 size=700x580 on=page.jpg
2026-12-02 11:59:53 UTC  CROP  P09 P09_c01.jpg scan_box=831,640,939,759 size=635x700 on=G01
2026-12-02 11:59:53 UTC  CROP  P11 P11_c01.jpg scan_box=1252,771,1329,858 size=620x700 on=G02
2026-12-02 11:59:54 UTC  CROP  P12 P12_c01.jpg scan_box=1345,746,1550,857 size=700x379 on=G02
2026-12-02 11:59:54 UTC  CROP  P13 P13_c01.jpg scan_box=880,861,1160,967 size=700x265 on=G02
2026-12-02 11:59:54 UTC  CROP  P14 P14_c01.jpg scan_box=1271,830,1630,956 size=700x246 on=G02
2026-12-02 11:59:54 UTC  CROP  P15 P15_c01.jpg scan_box=333,956,731,1083 size=700x223 on=G02
2026-12-02 11:59:54 UTC  CROP  P16 P16_c01.jpg scan_box=1175,948,1376,1053 size=700x366 on=G02
2026-12-02 11:59:54 UTC  CROP  P17 P17_c01.jpg scan_box=165,1177,495,1289 size=700x238 on=G02
2026-12-02 11:59:55 UTC  CROP  P19 P19_c01.jpg scan_box=936,1383,1032,1481 size=686x700 on=G03
2026-12-02 11:59:55 UTC  CROP  P22 P22_c01.jpg scan_box=488,1773,768,1886 size=700x282 on=G03
2026-12-02 11:59:55 UTC  CROP  P23 P23_c01.jpg scan_box=838,1728,1383,1866 size=700x177 on=G03
2026-12-02 11:59:55 UTC  CROP  P25 P25_c01.jpg scan_box=859,1866,1275,1956 size=700x151 on=G04
2026-12-02 11:59:55 UTC  CROP  P26 P26_c01.jpg scan_box=307,1977,571,2082 size=700x278 on=G04
2026-12-02 11:59:56 UTC  CROP  P27 P27_c01.jpg scan_box=645,1954,842,2057 size=700x366 on=G04
2026-12-02 11:59:56 UTC  CROP  P28 P28_c01.jpg scan_box=1085,1976,1333,2076 size=700x282 on=G04
2026-12-02 11:59:56 UTC  CROP  P30 P30_c01.jpg scan_box=1178,2013,1496,2131 size=700x260 on=G04
2026-12-02 11:59:56 UTC  CROP  P32 P32_c01.jpg scan_box=374,2192,747,2288 size=700x180 on=G05
2026-12-02 11:59:56 UTC  CROP  P33 P33_c01.jpg scan_box=173,2272,341,2358 size=700x358 on=G05
2026-12-02 11:59:57 UTC  CROP  P34 P34_c01.jpg scan_box=648,2279,1044,2350 size=700x126 on=G05
2026-12-02 11:59:57 UTC  CROP  P35 P35_c01.jpg scan_box=1202,2261,1554,2351 size=700x179 on=G05
2026-12-02 12:01:48 UTC  READINGS  places=27 letters=52 seen_sha256=e147b91ef231d28a292077b6e1f017becf98f6681a8fc6db1f0bff806ff46fd8
2026-12-02 12:03:24 UTC  CROP  P32 P32_c02.jpg scan_box=600,2214,737,2278 size=700x327 on=G05
2026-12-02 12:03:24 UTC  CROP  P35 P35_c02.jpg scan_box=1370,2267,1548,2342 size=700x295 on=G05
2026-12-02 12:05:50 UTC  APPLY  places=27 changed=7 page_sha256=db26ad254b6382307953e6efb5ed965240ff8591ef9c2c02d2cef06a44c07a86 answers_sha256=5572c6faa314b4b9d497c943991a78b62d3c5a5dfea9b80aa83d45b956746f01 unknown_commands=0
2026-12-02 12:05:50 UTC  DONE  all conditions hold
2026-12-02 12:15:34 UTC  DONE  all conditions hold
```
