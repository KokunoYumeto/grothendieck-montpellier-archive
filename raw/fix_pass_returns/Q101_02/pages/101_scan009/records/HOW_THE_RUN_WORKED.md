# How the run worked: Q101_02_101_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_02_101_009

Page: cote 101, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:25:21 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=8
2026-12-02 11:26:51 UTC  CROP  P01 P01_c01.jpg scan_box=545,175,896,513 size=700x674
2026-12-02 11:26:51 UTC  CROP  P01 P01_c02.jpg scan_box=930,174,1211,505 size=594x700
2026-12-02 11:26:51 UTC  CROP  P02 P02_c01.jpg scan_box=257,613,546,739 size=700x305
2026-12-02 11:26:51 UTC  CROP  P03 P03_c01.jpg scan_box=663,743,823,824 size=700x354
2026-12-02 11:26:52 UTC  CROP  P03 P03_c02.jpg scan_box=963,730,1298,949 size=700x458 on=G02
2026-12-02 11:26:52 UTC  CROP  P04 P04_c01.jpg scan_box=106,888,400,971 size=700x198 on=G02
2026-12-02 11:26:52 UTC  CROP  P05 P05_c01.jpg scan_box=517,1066,775,1261 size=700x529 on=M01
2026-12-02 11:26:52 UTC  CROP  P05 P05_c02.jpg scan_box=361,1279,821,1406 size=700x193 on=M01
2026-12-02 11:26:52 UTC  CROP  P06 P06_c01.jpg scan_box=579,1640,732,1725 size=700x389
2026-12-02 11:26:53 UTC  CROP  P07 P07_c01.jpg scan_box=72,1770,244,1867 size=700x395
2026-12-02 11:26:53 UTC  CROP  P07 P07_c02.jpg scan_box=305,1770,494,1855 size=700x315
2026-12-02 11:26:53 UTC  CROP  P08 P08_c01.jpg scan_box=45,1841,133,1993 size=405x700 on=page.jpg
2026-12-02 11:26:53 UTC  CROP  P09 P09_c01.jpg scan_box=266,233,427,464 size=488x700 on=G01
2026-12-02 11:28:25 UTC  READINGS  places=9 letters=17 seen_sha256=a8bf85fd8354e8aed7e9bca30e0e0095709b53df618ee72a1215b9aef9a3b809
2026-12-02 11:29:15 UTC  CROP  P03 P03_c03.jpg scan_box=658,857,772,940 size=700x510 on=G02
2026-12-02 11:31:30 UTC  CROP  X01 X01_c01.jpg scan_box=776,991,888,1055 size=700x400 on=G02
2026-12-02 11:31:30 UTC  CROP  X02 X02_c01.jpg scan_box=1137,1048,1454,1153 size=700x232 on=G02
2026-12-02 11:33:05 UTC  APPLY  places=9 changed=3 page_sha256=90020e940697c456bae69b40d6cbc3df72fa5ceca6181f359606f499fdddcfc9 answers_sha256=6324f284183edaf7a72817e6b04bc6d09daccf41e439ef191ebd33b1bb2f8e33 unknown_commands=0
2026-12-02 11:33:05 UTC  DONE  all conditions hold
2026-12-02 12:19:20 UTC  DONE  all conditions hold
```
