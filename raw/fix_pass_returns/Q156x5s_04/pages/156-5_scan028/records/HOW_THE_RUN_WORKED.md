# How the run worked: Q156x5s_04_156-5_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x5s_04_156-5_028

Page: cote 156-5, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 16:01:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:54:18 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=14
2026-12-02 15:55:31 UTC  CROP  P02 P02_c01.jpg scan_box=761,198,1247,305 size=700x154 on=G01
2026-12-02 15:55:31 UTC  CROP  P05 P05_c01.jpg scan_box=800,460,1246,598 size=700x217 on=G02
2026-12-02 15:55:31 UTC  CROP  P06 P06_c01.jpg scan_box=880,719,1478,842 size=700x144 on=G02
2026-12-02 15:55:31 UTC  CROP  P07 P07_c01.jpg scan_box=658,1057,1010,1164 size=700x213 on=G03
2026-12-02 15:55:31 UTC  CROP  P08 P08_c01.jpg scan_box=871,1259,1128,1541 size=638x700 on=G03
2026-12-02 15:55:31 UTC  CROP  P09 P09_c01.jpg scan_box=753,1952,853,2097 size=483x700 on=G04
2026-12-02 15:55:32 UTC  CROP  P10 P10_c01.jpg scan_box=855,2098,1179,2196 size=700x212 on=G05
2026-12-02 15:55:32 UTC  CROP  P10 P10_c02.jpg scan_box=1240,2088,1663,2199 size=700x184 on=G05
2026-12-02 15:55:32 UTC  CROP  P13 P13_c01.jpg scan_box=1089,2210,1171,2270 size=700x512 on=G05
2026-12-02 15:55:32 UTC  CROP  P14 P14_c01.jpg scan_box=1336,2184,1605,2333 size=700x388 on=G05
2026-12-02 15:56:40 UTC  CROP  P10 P10_c03.jpg scan_box=1254,2108,1365,2188 size=700x505 on=G05
2026-12-02 15:56:40 UTC  CROP  X01 X01_c01.jpg scan_box=1234,284,1382,391 size=700x506 on=G01
2026-12-02 15:57:50 UTC  READINGS  places=9 letters=11 seen_sha256=2785a140973444dd891a5e6340dfff92e0a38e1cb8e4b7df3e69fc671dacc6be
2026-12-02 16:01:48 UTC  APPLY  places=9 changed=8 page_sha256=cd50849b4867342cb415af0008c6e62f9a9f637a28252593ea0e407f4f315fe0 answers_sha256=134bc9024d6eff0be231805fcc2e174f726bfb01ec8ccf916407901c78865eaa unknown_commands=0
2026-12-02 16:01:49 UTC  DONE  all conditions hold
```
