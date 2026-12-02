# How the run worked: Q31_04_31_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q31_04_31_071

Page: cote 31, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 09:18:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:06 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=15
2026-12-02 08:35:18 UTC  CROP  P01 P01_c01.jpg scan_box=249,117,474,201 size=700x261
2026-12-02 08:35:18 UTC  CROP  P03 P03_c01.jpg scan_box=330,631,418,739 size=570x700
2026-12-02 08:35:19 UTC  CROP  P04 P04_c01.jpg scan_box=370,700,532,774 size=700x320
2026-12-02 08:35:19 UTC  CROP  P06 P06_c01.jpg scan_box=804,616,1084,697 size=700x202
2026-12-02 08:35:19 UTC  CROP  P07 P07_c01.jpg scan_box=814,704,1135,790 size=700x188
2026-12-02 08:35:19 UTC  CROP  P08 P08_c01.jpg scan_box=1282,62,1396,283 size=361x700 on=G01
2026-12-02 08:35:19 UTC  CROP  P09 P09_c01.jpg scan_box=1244,317,1636,512 size=700x348 on=G01
2026-12-02 08:35:20 UTC  CROP  P10 P10_c01.jpg scan_box=1259,529,1526,631 size=700x267 on=G02
2026-12-02 08:35:20 UTC  CROP  P12 P12_c01.jpg scan_box=936,873,1289,956 size=700x165
2026-12-02 08:35:20 UTC  CROP  P13 P13_c01.jpg scan_box=991,971,1159,1060 size=700x371
2026-12-02 08:35:20 UTC  CROP  P14 P14_c01.jpg scan_box=345,1058,760,1150 size=700x155 on=G03
2026-12-02 08:35:20 UTC  CROP  P15 P15_c01.jpg scan_box=424,1178,845,1291 size=700x188 on=G03
2026-12-02 08:35:20 UTC  CROP  P16 P16_c01.jpg scan_box=555,1327,1133,1473 size=700x177
2026-12-02 08:35:21 UTC  CROP  P17 P17_c01.jpg scan_box=339,1531,820,1635 size=700x151
2026-12-02 08:35:32 UTC  CROP  P18 P18_c01.jpg scan_box=168,1660,369,1738 size=700x272 on=G04
2026-12-02 08:35:33 UTC  CROP  P19 P19_c01.jpg scan_box=488,1755,1175,1835 size=700x82
2026-12-02 08:35:33 UTC  CROP  P20 P20_c01.jpg scan_box=967,1997,1235,2142 size=700x379
2026-12-02 08:36:01 UTC  CROP  P21 P21_c01.jpg scan_box=84,2074,144,2132 size=700x677 on=G04
2026-12-02 08:36:01 UTC  CROP  P10 P10_c02.jpg scan_box=1298,741,1661,979 size=700x459 on=G02
2026-12-02 08:36:01 UTC  CROP  P13 P13_c02.jpg scan_box=1223,972,1389,1058 size=700x363
2026-12-02 08:36:02 UTC  CROP  P19 P19_c02.jpg scan_box=1304,1455,1586,1598 size=700x355 on=G03
2026-12-02 08:36:02 UTC  CROP  P20 P20_c02.jpg scan_box=1269,1994,1609,2119 size=700x257
2026-12-02 08:36:50 UTC  READINGS  places=18 letters=36 seen_sha256=b1518db9f4fc2e8667f5200b77eb68c2315efdcf9bd3537f5e2bb169630adfaa
2026-12-02 08:37:46 UTC  CROP  P19 P19_c03.jpg scan_box=600,1767,759,1821 size=700x238
2026-12-02 08:37:46 UTC  CROP  P21 P21_c02.jpg scan_box=1299,734,1664,978 size=700x468 on=G02
2026-12-02 08:37:47 UTC  CROP  P09 P09_c02.jpg scan_box=1483,317,1636,394 size=700x352 on=G01
2026-12-02 08:39:32 UTC  APPLY  places=18 changed=7 page_sha256=472ddc65c97105363e0feffa82896920877a595deb0669b2501b5c6439dfe4c4 answers_sha256=3ec788f85fb7e235dda71e50d011c4bfcd574dff65699d38e7e8596eab6fe11e unknown_commands=0
2026-12-02 08:39:32 UTC  DONE  all conditions hold
2026-12-02 09:14:19 UTC  APPLY  places=18 changed=7 page_sha256=e001f8cd7372d8a37c55658bdcbe4252d237b3de604767c77fda76c5a73a8fde answers_sha256=45b7acb9b684f6fe6f6a4787a5ba69bf668938fab9f0cada93705ee19662a3df unknown_commands=0
2026-12-02 09:14:19 UTC  DONE  all conditions hold
2026-12-02 09:18:19 UTC  DONE  all conditions hold
```
