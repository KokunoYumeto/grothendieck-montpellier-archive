# How the run worked: Q19_01_19_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_01_19_004

Page: cote 19, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 10:05:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:50 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=16
2026-12-02 09:25:51 UTC  CROP  P01 P01_c01.jpg scan_box=161,40,418,114 size=700x202
2026-12-02 09:25:51 UTC  CROP  P02 P02_c01.jpg scan_box=294,117,484,213 size=700x354
2026-12-02 09:25:51 UTC  CROP  P03 P03_c01.jpg scan_box=723,134,848,204 size=700x392
2026-12-02 09:25:51 UTC  CROP  P04 P04_c01.jpg scan_box=485,217,670,307 size=700x341
2026-12-02 09:25:52 UTC  CROP  P04 P04_c02.jpg scan_box=759,218,957,302 size=700x297
2026-12-02 09:25:52 UTC  CROP  P05 P05_c01.jpg scan_box=762,381,906,435 size=700x262
2026-12-02 09:25:52 UTC  CROP  P06 P06_c01.jpg scan_box=598,529,751,606 size=700x352
2026-12-02 09:25:52 UTC  CROP  P06 P06_c02.jpg scan_box=828,516,1004,598 size=700x326
2026-12-02 09:25:52 UTC  CROP  P07 P07_c01.jpg scan_box=478,709,624,792 size=700x398
2026-12-02 09:25:52 UTC  CROP  P08 P08_c01.jpg scan_box=191,843,304,908 size=700x403
2026-12-02 09:25:53 UTC  CROP  P09 P09_c01.jpg scan_box=624,828,831,902 size=700x250
2026-12-02 09:25:53 UTC  CROP  P10 P10_c01.jpg scan_box=784,904,958,1034 size=700x523
2026-12-02 09:25:53 UTC  CROP  P10 P10_c02.jpg scan_box=755,1059,832,1123 size=700x582
2026-12-02 09:25:53 UTC  CROP  P11 P11_c01.jpg scan_box=1379,930,1625,1036 size=700x302
2026-12-02 09:25:53 UTC  CROP  P12 P12_c01.jpg scan_box=747,1102,993,1250 size=700x421
2026-12-02 09:25:54 UTC  CROP  P13 P13_c01.jpg scan_box=1038,1519,1373,1617 size=700x205
2026-12-02 09:25:54 UTC  CROP  P14 P14_c01.jpg scan_box=157,1745,286,1849 size=700x564
2026-12-02 09:25:54 UTC  CROP  P14 P14_c02.jpg scan_box=622,1689,910,1825 size=700x331
2026-12-02 09:25:54 UTC  CROP  P14 P14_c03.jpg scan_box=1113,1701,1393,1824 size=700x308
2026-12-02 09:25:54 UTC  CROP  P15 P15_c01.jpg scan_box=180,1919,327,1988 size=700x329
2026-12-02 09:25:55 UTC  CROP  P16 P16_c01.jpg scan_box=505,2021,775,2097 size=700x197
2026-12-02 09:25:55 UTC  CROP  P17 P17_c01.jpg scan_box=1449,2002,1642,2119 size=700x424 on=G05
2026-12-02 09:27:32 UTC  READINGS  places=17 letters=34 seen_sha256=9ca3c75d40dc2ebddd533b45d86e601ce1e912fea2bc8b52fb4e097972fc820a
2026-12-02 09:34:57 UTC  CROP  X01 X01_c01.jpg scan_box=672,136,753,183 size=700x406 on=G01
2026-12-02 09:37:56 UTC  APPLY  places=17 changed=7 page_sha256=5c47f2fcf28c23047758214715e50d2d64996727160cf1ff5ae3ce019f773dd5 answers_sha256=7d72ab128e5439f11b7f2d1cb780778ab9ddd6f3ed5ea452dcd38340c76f03af unknown_commands=0
2026-12-02 09:37:57 UTC  DONE  all conditions hold
2026-12-02 10:02:20 UTC  APPLY  places=17 changed=8 page_sha256=6f168bfbde8941048a514437c13ec39f8f2bcb0b157d65e77a4851a84d7e3cd9 answers_sha256=7d72ab128e5439f11b7f2d1cb780778ab9ddd6f3ed5ea452dcd38340c76f03af unknown_commands=0
2026-12-02 10:02:21 UTC  DONE  all conditions hold
2026-12-02 10:05:13 UTC  DONE  all conditions hold
```
