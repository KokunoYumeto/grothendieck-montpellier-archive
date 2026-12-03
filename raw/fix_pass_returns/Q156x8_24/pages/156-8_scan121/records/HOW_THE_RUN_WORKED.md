# How the run worked: Q156x8_24_156-8_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_24_156-8_121

Page: cote 156-8, scan 121. Written by tools/done.py from out/progress.log, 2026-12-03 15:27:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| PLAIN | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:23 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=16
2026-12-03 15:20:51 UTC  CROP  P01 P01_c01.jpg scan_box=986,128,1372,212 size=700x152
2026-12-03 15:20:51 UTC  CROP  P02 P02_c01.jpg scan_box=489,325,808,522 size=700x432
2026-12-03 15:20:52 UTC  CROP  P02 P02_c02.jpg scan_box=1258,235,1569,401 size=700x374
2026-12-03 15:20:52 UTC  CROP  P02 P02_c03.jpg scan_box=1261,429,1560,563 size=700x314
2026-12-03 15:20:52 UTC  CROP  P05 P05_c01.jpg scan_box=1472,800,1598,886 size=700x478
2026-12-03 15:20:53 UTC  CROP  P06 P06_c01.jpg scan_box=756,889,1035,989 size=700x251
2026-12-03 15:20:53 UTC  CROP  P07 P07_c01.jpg scan_box=767,995,1237,1084 size=700x133
2026-12-03 15:20:53 UTC  CROP  P08 P08_c01.jpg scan_box=672,1249,1031,1342 size=700x181
2026-12-03 15:20:53 UTC  CROP  P09 P09_c01.jpg scan_box=1049,1362,1624,1510 size=700x180 on=page.jpg
2026-12-03 15:20:54 UTC  CROP  P10 P10_c01.jpg scan_box=479,1765,784,1874 size=700x250
2026-12-03 15:20:54 UTC  CROP  P10 P10_c02.jpg scan_box=1049,1653,1405,1754 size=700x199
2026-12-03 15:20:54 UTC  CROP  P11 P11_c01.jpg scan_box=283,1894,717,1974 size=700x129
2026-12-03 15:20:55 UTC  CROP  P12 P12_c01.jpg scan_box=979,1858,1062,1936 size=700x658
2026-12-03 15:20:55 UTC  CROP  P13 P13_c01.jpg scan_box=282,1984,512,2076 size=700x280
2026-12-03 15:20:55 UTC  CROP  P14 P14_c01.jpg scan_box=608,2038,832,2172 size=700x419
2026-12-03 15:20:56 UTC  CROP  P14 P14_c02.jpg scan_box=974,2025,1358,2144 size=700x217
2026-12-03 15:20:56 UTC  CROP  P15 P15_c01.jpg scan_box=397,2151,898,2249 size=700x137
2026-12-03 15:20:56 UTC  CROP  P16 P16_c01.jpg scan_box=1212,2211,1577,2272 size=700x117
2026-12-03 15:20:57 UTC  CROP  P17 P17_c01.jpg scan_box=333,2286,522,2346 size=700x222
2026-12-03 15:20:57 UTC  CROP  P18 P18_c01.jpg scan_box=19,2163,311,2359 size=700x470 on=page.jpg
2026-12-03 15:20:57 UTC  CROP  P19 P19_c01.jpg scan_box=1400,183,1668,402 size=700x572 on=page.jpg
2026-12-03 15:22:50 UTC  READINGS  places=17 letters=32 seen_sha256=e3f9a49f3226a15380a162d532bfb97118747969b1c241d4f269a58d3971a2fb
2026-12-03 15:27:02 UTC  APPLY  places=17 changed=11 page_sha256=36a8d2f647ff1c1cfd6eca4e582210e33cab5641d6685f4b6d69995a22b20598 answers_sha256=23a73a881bcd4659a32c566906b912311f76685303037befeaecd3c1a199133a unknown_commands=0
2026-12-03 15:27:02 UTC  DONE  all conditions hold
```
