# How the run worked: Q21_02_21_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_02_21_009

Page: cote 21, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:55:44 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=40
2026-12-02 08:57:39 UTC  CROP  P07 P07_c01.jpg scan_box=908,621,1159,666 size=700x125
2026-12-02 08:57:39 UTC  CROP  P09 P09_c01.jpg scan_box=378,667,803,712 size=700x74
2026-12-02 08:57:39 UTC  CROP  P10 P10_c01.jpg scan_box=1145,673,1237,724 size=700x388
2026-12-02 08:57:39 UTC  CROP  P11 P11_c01.jpg scan_box=389,715,539,768 size=700x247
2026-12-02 08:57:39 UTC  CROP  P14 P14_c01.jpg scan_box=391,764,480,834 size=700x551
2026-12-02 08:57:40 UTC  CROP  P19 P19_c01.jpg scan_box=506,1002,592,1046 size=700x358
2026-12-02 08:57:40 UTC  CROP  P32 P32_c01.jpg scan_box=505,1638,595,1705 size=700x521
2026-12-02 08:57:40 UTC  CROP  P32 P32_c02.jpg scan_box=925,1641,1225,1705 size=700x149
2026-12-02 08:57:40 UTC  CROP  P34 P34_c01.jpg scan_box=1450,1711,1529,1761 size=700x443
2026-12-02 08:57:40 UTC  CROP  P34 P34_c02.jpg scan_box=194,1738,259,1786 size=700x517
2026-12-02 08:57:40 UTC  CROP  P37 P37_c01.jpg scan_box=988,1809,1069,1858 size=700x423
2026-12-02 08:57:40 UTC  CROP  P38 P38_c01.jpg scan_box=694,1853,806,1919 size=700x412
2026-12-02 08:57:41 UTC  CROP  P39 P39_c01.jpg scan_box=585,1906,1022,1970 size=700x103
2026-12-02 08:57:41 UTC  CROP  P40 P40_c01.jpg scan_box=605,2014,1069,2083 size=700x104
2026-12-02 08:57:41 UTC  CROP  P20 P20_c01.jpg scan_box=1034,1003,1094,1061 size=700x677
2026-12-02 08:57:41 UTC  CROP  P22 P22_c01.jpg scan_box=898,1062,1037,1121 size=700x297
2026-12-02 08:58:25 UTC  READINGS  places=12 letters=24 seen_sha256=a2a65677586f1cdb4153e9fd0cd5d540e04f574e95f5364f0d8e99717cccfe5e
2026-12-02 09:01:19 UTC  APPLY  places=12 changed=7 page_sha256=0b516e30b3716342b6b83b1920318c337fe2231dc8762456841e40a3decca5d6 answers_sha256=30be5620c4c8b91e86894a30cb38ee756dfb84c7d91ca5f6e23c6215ea93bab9 unknown_commands=0
2026-12-02 09:01:19 UTC  DONE  all conditions hold
2026-12-02 09:38:39 UTC  APPLY  places=12 changed=7 page_sha256=1d6adca42c9a513477e6e37f06cf2a0172c5bfe169e1189a52007f1b88c40dd8 answers_sha256=01a356775b5d1595a13671b5a58bab544b98be5b28b21d974b235d26993f4c2e unknown_commands=0
2026-12-02 09:38:40 UTC  DONE  all conditions hold
2026-12-02 09:40:30 UTC  DONE  all conditions hold
```
