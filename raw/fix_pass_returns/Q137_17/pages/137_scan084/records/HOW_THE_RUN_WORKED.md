# How the run worked: Q137_17_137_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_17_137_084

Page: cote 137, scan 84. Written by tools/done.py from out/progress.log, 2026-12-03 12:32:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 7 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 15 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:23:57 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=25
2026-12-03 12:24:55 UTC  CROP  P02 P02_c01.jpg scan_box=378,158,522,227 size=700x335
2026-12-03 12:24:56 UTC  CROP  P04 P04_c01.jpg scan_box=812,156,1070,226 size=700x190
2026-12-03 12:24:56 UTC  CROP  P05 P05_c01.jpg scan_box=225,248,343,302 size=700x320
2026-12-03 12:24:56 UTC  CROP  P06 P06_c01.jpg scan_box=868,224,1184,293 size=700x153
2026-12-03 12:24:56 UTC  CROP  P07 P07_c01.jpg scan_box=401,297,580,370 size=700x285
2026-12-03 12:24:56 UTC  CROP  P07 P07_c02.jpg scan_box=571,299,916,369 size=700x142
2026-12-03 12:24:56 UTC  CROP  P08 P08_c01.jpg scan_box=239,463,304,519 size=700x603
2026-12-03 12:24:56 UTC  CROP  P09 P09_c01.jpg scan_box=416,464,499,522 size=700x489
2026-12-03 12:24:57 UTC  CROP  P10 P10_c01.jpg scan_box=1098,429,1328,503 size=700x225
2026-12-03 12:24:57 UTC  CROP  P11 P11_c01.jpg scan_box=1053,515,1129,590 size=700x691
2026-12-03 12:24:57 UTC  CROP  P12 P12_c01.jpg scan_box=747,598,804,656 size=688x700
2026-12-03 12:24:57 UTC  CROP  P13 P13_c01.jpg scan_box=892,596,1022,656 size=700x323
2026-12-03 12:24:57 UTC  CROP  P15 P15_c01.jpg scan_box=947,936,1027,1007 size=700x621
2026-12-03 12:24:57 UTC  CROP  P17 P17_c01.jpg scan_box=846,1384,938,1474 size=700x685
2026-12-03 12:24:57 UTC  CROP  P18 P18_c01.jpg scan_box=955,1391,1122,1461 size=700x293
2026-12-03 12:24:58 UTC  CROP  P20 P20_c01.jpg scan_box=693,1677,1457,1817 size=700x128 on=page.jpg
2026-12-03 12:24:58 UTC  CROP  P21 P21_c01.jpg scan_box=792,1818,851,1889 size=582x700
2026-12-03 12:24:58 UTC  CROP  P22 P22_c01.jpg scan_box=984,1808,1142,1876 size=700x301
2026-12-03 12:24:58 UTC  CROP  P23 P23_c01.jpg scan_box=493,2093,577,2149 size=700x467
2026-12-03 12:24:58 UTC  CROP  P24 P24_c01.jpg scan_box=1041,2031,1335,2100 size=700x164
2026-12-03 12:24:58 UTC  CROP  P25 P25_c01.jpg scan_box=761,2101,1051,2193 size=700x222
2026-12-03 12:24:58 UTC  CROP  P25 P25_c02.jpg scan_box=1060,2097,1357,2183 size=700x203
2026-12-03 12:26:35 UTC  CROP  P20 P20_c02.jpg scan_box=1135,1659,1479,1787 size=700x260 on=page.jpg
2026-12-03 12:27:01 UTC  READINGS  places=20 letters=34 seen_sha256=064f7b431af2f58a59913d2417ea9b69559c88918e26511e9cd37a0bedd69991
2026-12-03 12:30:59 UTC  APPLY  places=20 changed=11 page_sha256=a7d54d14d34bed953b3f1bf67973de88048060faab8a6b4ac4679ba20d9787a7 answers_sha256=996b2e49dccd16313ff1041cf04e3b1889d71bc84f269d17d41dc3c034da760e unknown_commands=0
2026-12-03 12:30:59 UTC  DONE  all conditions hold
2026-12-03 12:32:01 UTC  DONE  all conditions hold
```
