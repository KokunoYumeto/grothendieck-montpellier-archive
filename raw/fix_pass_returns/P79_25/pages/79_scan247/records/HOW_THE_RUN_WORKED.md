# How the run worked: P79_25_79_247

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_25_79_247

Page: cote 79, scan 247. Written by tools/done.py from out/progress.log, 2026-12-02 08:40:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:30:11 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=32
2026-12-02 08:32:09 UTC  CROP  P02 P02_c01.jpg scan_box=311,153,467,237 size=700x377
2026-12-02 08:32:09 UTC  CROP  P04 P04_c01.jpg scan_box=1094,150,1365,245 size=700x245
2026-12-02 08:32:10 UTC  CROP  P06 P06_c01.jpg scan_box=602,344,954,509 size=700x328
2026-12-02 08:32:10 UTC  CROP  P06 P06_c02.jpg scan_box=1239,332,1650,439 size=700x182
2026-12-02 08:32:10 UTC  CROP  P07 P07_c01.jpg scan_box=931,613,1284,716 size=700x204
2026-12-02 08:32:10 UTC  CROP  P07 P07_c02.jpg scan_box=953,715,1292,811 size=700x198
2026-12-02 08:32:10 UTC  CROP  P09 P09_c01.jpg scan_box=998,815,1231,913 size=700x294
2026-12-02 08:32:11 UTC  CROP  P11 P11_c01.jpg scan_box=283,1042,389,1128 size=700x568
2026-12-02 08:32:11 UTC  CROP  P12 P12_c01.jpg scan_box=980,975,1334,1078 size=700x204
2026-12-02 08:32:11 UTC  CROP  P13 P13_c01.jpg scan_box=613,1176,1041,1299 size=700x201
2026-12-02 08:32:11 UTC  CROP  P13 P13_c02.jpg scan_box=1155,1101,1666,1271 size=700x233
2026-12-02 08:32:11 UTC  CROP  P14 P14_c01.jpg scan_box=716,1296,1077,1392 size=700x186
2026-12-02 08:32:11 UTC  CROP  P15 P15_c01.jpg scan_box=586,1461,1108,1570 size=700x146
2026-12-02 08:32:12 UTC  CROP  P16 P16_c01.jpg scan_box=515,1598,816,1691 size=700x216
2026-12-02 08:32:12 UTC  CROP  P17 P17_c01.jpg scan_box=1543,1542,1664,1644 size=700x590
2026-12-02 08:32:12 UTC  CROP  P20 P20_c01.jpg scan_box=641,1783,796,1866 size=700x375
2026-12-02 08:32:12 UTC  CROP  P21 P21_c01.jpg scan_box=1353,1819,1468,1912 size=700x566
2026-12-02 08:32:12 UTC  CROP  P23 P23_c01.jpg scan_box=1393,1888,1632,1989 size=700x296
2026-12-02 08:32:12 UTC  CROP  P24 P24_c01.jpg scan_box=720,2032,794,2115 size=624x700
2026-12-02 08:32:13 UTC  CROP  P25 P25_c01.jpg scan_box=840,2024,931,2109 size=700x654
2026-12-02 08:32:13 UTC  CROP  P32 P32_c01.jpg scan_box=1236,2214,1606,2312 size=700x185
2026-12-02 08:33:26 UTC  READINGS  places=18 letters=34 seen_sha256=1a5ac2ff9b765af11553f9cb36da66b51509e053071ee9176ebd9bf18778d0b2
2026-12-02 08:34:58 UTC  CROP  P16 P16_c02.jpg scan_box=654,1607,793,1683 size=700x383
2026-12-02 08:37:11 UTC  APPLY  places=18 changed=7 page_sha256=5ba750225e9445d119a2a7f75ec9bc0d750b73ee2f1edfd77715783943571e47 answers_sha256=935b4976ef094453832b9f1be7946b4862750f87ce56ce7c1f7182caffa79771 unknown_commands=0
2026-12-02 08:37:11 UTC  DONE  all conditions hold
2026-12-02 08:40:14 UTC  APPLY  places=18 changed=7 page_sha256=5ba750225e9445d119a2a7f75ec9bc0d750b73ee2f1edfd77715783943571e47 answers_sha256=ba2b10c346de6e5f9e9d08a97146bbb409d7db9c6938a9f453f9fb48a3f316f3 unknown_commands=0
2026-12-02 08:40:14 UTC  DONE  all conditions hold
```
