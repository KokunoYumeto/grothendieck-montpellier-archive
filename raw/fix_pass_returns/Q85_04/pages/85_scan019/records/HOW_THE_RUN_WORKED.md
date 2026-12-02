# How the run worked: Q85_04_85_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_04_85_019

Page: cote 85, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:34:23 UTC  PLACES  places=18 pictures=7 his=0 placed_by_map=19
2026-12-02 08:36:32 UTC  CROP  P03 P03_c01.jpg scan_box=317,316,618,427 size=700x258
2026-12-02 08:36:32 UTC  CROP  P04 P04_c01.jpg scan_box=1257,300,1630,400 size=700x188
2026-12-02 08:36:32 UTC  CROP  P05 P05_c01.jpg scan_box=320,424,861,504 size=700x104
2026-12-02 08:36:32 UTC  CROP  P06 P06_c01.jpg scan_box=1028,422,1186,493 size=700x315
2026-12-02 08:36:33 UTC  CROP  P07 P07_c01.jpg scan_box=323,519,594,606 size=700x225
2026-12-02 08:36:33 UTC  CROP  P09 P09_c01.jpg scan_box=775,615,1122,728 size=700x228
2026-12-02 08:36:33 UTC  CROP  P10 P10_c01.jpg scan_box=439,722,638,807 size=700x299
2026-12-02 08:36:33 UTC  CROP  P11 P11_c01.jpg scan_box=939,741,1013,838 size=534x700
2026-12-02 08:36:33 UTC  CROP  P12 P12_c01.jpg scan_box=534,927,710,1051 size=700x493
2026-12-02 08:36:33 UTC  CROP  P13 P13_c01.jpg scan_box=324,811,1155,890 size=700x67
2026-12-02 08:36:33 UTC  CROP  P14 P14_c01.jpg scan_box=1147,903,1237,989 size=700x669
2026-12-02 08:36:34 UTC  CROP  P15 P15_c01.jpg scan_box=741,1014,1101,1123 size=700x212
2026-12-02 08:36:34 UTC  CROP  P16 P16_c01.jpg scan_box=1157,1012,1473,1103 size=700x202
2026-12-02 08:36:34 UTC  CROP  P17 P17_c01.jpg scan_box=662,1113,1251,1212 size=700x118
2026-12-02 08:36:34 UTC  CROP  P18 P18_c01.jpg scan_box=314,1752,482,1838 size=700x358
2026-12-02 08:36:34 UTC  CROP  P19 P19_c01.jpg scan_box=776,1805,971,1908 size=700x370
2026-12-02 08:36:34 UTC  CROP  P20 P20_c01.jpg scan_box=1524,2206,1652,2334 size=700x700 on=page.jpg
2026-12-02 08:36:34 UTC  CROP  P21 P21_c01.jpg scan_box=23,1518,291,2262 size=252x700 on=page.jpg
2026-12-02 08:38:21 UTC  CROP  P18 P18_c02.jpg scan_box=473,1751,573,1822 size=700x497 on=G06
2026-12-02 08:39:03 UTC  READINGS  places=18 letters=35 seen_sha256=a9502dbacdc94a4e6fc011833920ccfafe068b4ca25a7ed11054acd7e9ff5826
2026-12-02 08:40:42 UTC  CROP  P03 P03_c02.jpg scan_box=652,328,1008,420 size=700x181
2026-12-02 08:42:47 UTC  APPLY  places=18 changed=11 page_sha256=cb1f7d1663d92886a2bff3490e313b35a87b22761b3ce907756c5c9b7274b4f8 answers_sha256=b0e61c5c69172fc8f08f7465fc812afc9ccf6b8ab7669ea7c9b9c5f70f76dc89 unknown_commands=0
2026-12-02 08:42:47 UTC  DONE  all conditions hold
2026-12-02 09:18:43 UTC  DONE  all conditions hold
2026-12-02 09:19:41 UTC  DONE  all conditions hold
```
