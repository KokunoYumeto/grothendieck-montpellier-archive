# How the run worked: Q31_14_31_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_14_31_050

Page: cote 31, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 08:58:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 10 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 6 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:23:31 UTC  PLACES  places=23 pictures=4 his=0 placed_by_map=34
2026-12-02 08:26:31 UTC  CROP  P01 P01_c01.jpg scan_box=224,52,440,112 size=700x194
2026-12-02 08:26:32 UTC  CROP  P03 P03_c01.jpg scan_box=636,156,713,208 size=700x473
2026-12-02 08:26:32 UTC  CROP  P04 P04_c01.jpg scan_box=509,227,566,294 size=596x700
2026-12-02 08:26:32 UTC  CROP  P05 P05_c01.jpg scan_box=695,201,844,284 size=700x390
2026-12-02 08:26:32 UTC  CROP  P06 P06_c01.jpg scan_box=1389,235,1741,301 size=700x131
2026-12-02 08:26:32 UTC  CROP  P10 P10_c01.jpg scan_box=246,651,370,745 size=700x531
2026-12-02 08:26:32 UTC  CROP  P11 P11_c01.jpg scan_box=639,657,844,715 size=700x198
2026-12-02 08:26:33 UTC  CROP  P13 P13_c01.jpg scan_box=1536,635,1647,722 size=700x549
2026-12-02 08:26:33 UTC  CROP  P16 P16_c01.jpg scan_box=265,1014,343,1109 size=575x700
2026-12-02 08:26:33 UTC  CROP  P17 P17_c01.jpg scan_box=549,971,964,1065 size=700x159
2026-12-02 08:26:33 UTC  CROP  P18 P18_c01.jpg scan_box=1147,1011,1261,1097 size=700x528
2026-12-02 08:26:33 UTC  CROP  P20 P20_c01.jpg scan_box=250,1129,335,1184 size=700x453
2026-12-02 08:26:33 UTC  CROP  P21 P21_c01.jpg scan_box=481,1106,735,1179 size=700x201
2026-12-02 08:26:33 UTC  CROP  P22 P22_c01.jpg scan_box=1386,1167,1541,1258 size=700x411
2026-12-02 08:26:33 UTC  CROP  P23 P23_c01.jpg scan_box=660,1295,1158,1372 size=700x108
2026-12-02 08:26:34 UTC  CROP  P24 P24_c01.jpg scan_box=1147,1370,1399,1456 size=700x239
2026-12-02 08:26:34 UTC  CROP  P27 P27_c01.jpg scan_box=1013,1455,1164,1532 size=700x357
2026-12-02 08:26:34 UTC  CROP  P31 P31_c01.jpg scan_box=635,1763,718,1830 size=700x565
2026-12-02 08:26:34 UTC  CROP  P33 P33_c01.jpg scan_box=1399,1722,1477,1790 size=700x610
2026-12-02 08:26:34 UTC  CROP  P34 P34_c01.jpg scan_box=1496,1718,1643,1793 size=700x357
2026-12-02 08:26:34 UTC  CROP  P35 P35_c01.jpg scan_box=624,1840,705,1907 size=700x579
2026-12-02 08:29:16 UTC  READINGS  places=23 letters=45 seen_sha256=5fdfe5db6f8221a1defc1ca35c1753aee234c09278ec151cc023efb45843b7c7
2026-12-02 08:33:35 UTC  CROP  P07 P07_c01.jpg scan_box=659,321,862,385 size=700x221
2026-12-02 08:33:35 UTC  CROP  P14 P14_c01.jpg scan_box=1304,741,1625,824 size=700x181
2026-12-02 08:33:35 UTC  CROP  P19 P19_c01.jpg scan_box=1458,1381,1626,1475 size=700x392
2026-12-02 08:34:46 UTC  CROP  P19 P19_c02.jpg scan_box=1490,992,1667,1086 size=700x372 on=G02
2026-12-02 08:34:46 UTC  CROP  X02 X02_c01.jpg scan_box=1304,741,1625,824 size=700x181 on=G02
2026-12-02 08:34:46 UTC  CROP  X03 X03_c01.jpg scan_box=1239,911,1388,976 size=700x305 on=G02
2026-12-02 08:38:50 UTC  APPLY  places=23 changed=14 page_sha256=bb52318339cbf4c11cd264321d920f0043d5425515289489fede8f1f7f04eeb6 answers_sha256=696d9c37d1badd4bb0ebd043ec109b8db319711878be3b463bb019ac87a831a2 unknown_commands=0
2026-12-02 08:38:50 UTC  DONE  all conditions hold
2026-12-02 08:58:13 UTC  DONE  all conditions hold
```
