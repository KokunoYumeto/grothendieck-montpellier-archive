# How the run worked: Q67_13_67_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_13_67_071

Page: cote 67, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 12 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| PLAIN | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 25 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 9 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:03:18 UTC  PLACES  places=29 pictures=4 his=0 placed_by_map=30
2026-12-02 09:05:49 UTC  CROP  P01 P01_c01.jpg scan_box=1299,160,1576,244 size=700x212
2026-12-02 09:05:49 UTC  CROP  P02 P02_c01.jpg scan_box=1141,244,1648,335 size=700x126
2026-12-02 09:05:49 UTC  CROP  P03 P03_c01.jpg scan_box=1086,331,1650,427 size=700x119
2026-12-02 09:05:49 UTC  CROP  P04 P04_c01.jpg scan_box=959,411,1051,473 size=700x472
2026-12-02 09:05:50 UTC  CROP  P05 P05_c01.jpg scan_box=586,463,1085,540 size=700x108
2026-12-02 09:05:50 UTC  CROP  P06 P06_c01.jpg scan_box=953,521,1082,600 size=700x429
2026-12-02 09:05:50 UTC  CROP  P07 P07_c01.jpg scan_box=1299,775,1401,841 size=700x453
2026-12-02 09:05:50 UTC  CROP  P08 P08_c01.jpg scan_box=830,720,1576,809 size=700x84
2026-12-02 09:05:50 UTC  CROP  P09 P09_c01.jpg scan_box=1488,777,1608,852 size=700x438
2026-12-02 09:05:50 UTC  CROP  P10 P10_c01.jpg scan_box=1157,958,1261,1026 size=700x458
2026-12-02 09:05:51 UTC  CROP  P12 P12_c01.jpg scan_box=394,192,515,367 size=484x700 on=G01
2026-12-02 09:05:51 UTC  CROP  P13 P13_c01.jpg scan_box=1260,1261,1358,1334 size=700x521
2026-12-02 09:05:51 UTC  CROP  P14 P14_c01.jpg scan_box=819,1327,1079,1407 size=700x215
2026-12-02 09:05:51 UTC  CROP  P15 P15_c01.jpg scan_box=303,1421,392,1497 size=700x598
2026-12-02 09:05:51 UTC  CROP  P17 P17_c01.jpg scan_box=851,1483,1081,1601 size=700x359
2026-12-02 09:05:51 UTC  CROP  P18 P18_c01.jpg scan_box=592,1615,809,1697 size=700x265
2026-12-02 09:05:52 UTC  CROP  P20 P20_c01.jpg scan_box=690,1711,805,1773 size=700x377
2026-12-02 09:05:52 UTC  CROP  P30 P30_c01.jpg scan_box=730,1914,825,1984 size=700x516
2026-12-02 09:05:52 UTC  CROP  P31 P31_c01.jpg scan_box=355,2060,590,2143 size=700x247
2026-12-02 09:05:52 UTC  CROP  P34 P34_c01.jpg scan_box=635,2158,721,2225 size=700x545
2026-12-02 09:05:52 UTC  CROP  P37 P37_c01.jpg scan_box=461,2227,561,2304 size=700x539
2026-12-02 09:05:53 UTC  CROP  P38 P38_c01.jpg scan_box=15,31,518,578 size=644x700 on=page.jpg
2026-12-02 09:05:53 UTC  CROP  P39 P39_c01.jpg scan_box=107,119,533,486 size=700x603 on=page.jpg
2026-12-02 09:08:07 UTC  READINGS  places=29 letters=57 seen_sha256=2929cf9682794a910c3dcf2eab7c2473d898703aaeac955ff8b7134d5f45649e
2026-12-02 09:09:32 UTC  CROP  P12 P12_c02.jpg scan_box=309,196,402,315 size=547x700 on=G01
2026-12-02 09:09:32 UTC  CROP  X01 X01_c01.jpg scan_box=424,184,516,292 size=596x700 on=G01
2026-12-02 09:09:32 UTC  CROP  X02 X02_c01.jpg scan_box=297,1264,398,1348 size=700x582 on=G03
2026-12-02 09:09:32 UTC  CROP  P32 P32_c01.jpg scan_box=920,2066,1280,2160 size=700x183
2026-12-02 09:09:32 UTC  CROP  P35 P35_c01.jpg scan_box=854,2152,1074,2228 size=700x242
2026-12-02 09:09:33 UTC  CROP  P39 P39_c02.jpg scan_box=203,95,565,191 size=700x186 on=page.jpg
2026-12-02 09:13:24 UTC  APPLY  places=29 changed=18 page_sha256=76de6c60ae058942b95bd3a569656269fc8ff7faf8de1488321ed9e6ca8d5ac1 answers_sha256=84c3e95e1b35e979119588081c0504f20c02a1b4561e16361b0fb0b41fe3e063 unknown_commands=0
2026-12-02 09:13:25 UTC  DONE  all conditions hold
2026-12-02 09:43:20 UTC  APPLY  places=29 changed=18 page_sha256=76de6c60ae058942b95bd3a569656269fc8ff7faf8de1488321ed9e6ca8d5ac1 answers_sha256=cd1f24adcbb4a8af102fdc3c0d9f6e6ef24af4b95cf3d9717d4ed0a96e0beb41 unknown_commands=0
2026-12-02 09:43:20 UTC  DONE  all conditions hold
2026-12-02 09:48:02 UTC  DONE  all conditions hold
```
