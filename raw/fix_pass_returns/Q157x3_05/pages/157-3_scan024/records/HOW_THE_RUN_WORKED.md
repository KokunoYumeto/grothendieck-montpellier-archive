# How the run worked: Q157x3_05_157-3_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_05_157-3_024

Page: cote 157-3, scan 24. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:49 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=20
2026-12-03 15:53:45 UTC  CROP  P01 P01_c01.jpg scan_box=920,61,1000,131 size=700x612
2026-12-03 15:53:46 UTC  CROP  P02 P02_c01.jpg scan_box=810,353,1187,431 size=700x145
2026-12-03 15:53:46 UTC  CROP  P03 P03_c01.jpg scan_box=706,488,776,534 size=700x460
2026-12-03 15:53:46 UTC  CROP  P07 P07_c01.jpg scan_box=280,1227,561,1314 size=700x217
2026-12-03 15:53:46 UTC  CROP  P11 P11_c01.jpg scan_box=983,1531,1479,1654 size=700x174 on=G04
2026-12-03 15:53:47 UTC  CROP  P14 P14_c01.jpg scan_box=1127,1598,1394,1685 size=700x228
2026-12-03 15:53:47 UTC  CROP  P15 P15_c01.jpg scan_box=271,1759,522,1847 size=700x245
2026-12-03 15:53:47 UTC  CROP  P16 P16_c01.jpg scan_box=554,1741,914,1833 size=700x179
2026-12-03 15:53:47 UTC  CROP  P18 P18_c01.jpg scan_box=1046,2035,1182,2115 size=700x412
2026-12-03 15:53:48 UTC  CROP  P19 P19_c01.jpg scan_box=287,2232,354,2306 size=634x700 on=G05
2026-12-03 15:53:48 UTC  CROP  P20 P20_c01.jpg scan_box=1488,2213,1649,2317 size=700x452
2026-12-03 15:53:48 UTC  CROP  X01 X01_c01.jpg scan_box=907,567,1020,626 size=700x365 on=G02
2026-12-03 15:53:48 UTC  CROP  X02 X02_c01.jpg scan_box=999,1308,1116,1370 size=700x371 on=G03
2026-12-03 15:55:01 UTC  READINGS  places=11 letters=11 seen_sha256=216b97eb1bf47efc01b7e6e518d722b632bbaef2132e80420accffd2661d7df1
2026-12-03 15:56:46 UTC  APPLY  places=11 changed=9 page_sha256=559932e6a34f31712fee7beee58efe65bca782f384846cdb2ba2cbcea27df79f answers_sha256=66a4dcb0d741f200c03ddf795130de29e80c05f490ef39dfe57bbd67d6593119 unknown_commands=0
2026-12-03 15:56:46 UTC  DONE  all conditions hold
```
