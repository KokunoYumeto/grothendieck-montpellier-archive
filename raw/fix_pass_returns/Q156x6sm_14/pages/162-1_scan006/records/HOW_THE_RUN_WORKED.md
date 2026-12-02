# How the run worked: Q156x6sm_14_162-1_006

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6sm_14_162-1_006

Page: cote 162-1, scan 6. Written by tools/done.py from out/progress.log, 2026-12-02 16:27:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 16 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| low | 8 |
| medium | 13 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:47:49 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=33
2026-12-02 15:51:12 UTC  CROP  P01 P01_c01.jpg scan_box=274,38,444,115 size=700x317
2026-12-02 15:51:12 UTC  CROP  P02 P02_c01.jpg scan_box=507,36,818,120 size=700x189
2026-12-02 15:51:12 UTC  CROP  P03 P03_c01.jpg scan_box=610,104,788,179 size=700x295
2026-12-02 15:51:12 UTC  CROP  P04 P04_c01.jpg scan_box=1176,157,1619,222 size=700x103
2026-12-02 15:51:12 UTC  CROP  P07 P07_c01.jpg scan_box=1161,359,1515,430 size=700x140
2026-12-02 15:51:12 UTC  CROP  P08 P08_c01.jpg scan_box=622,402,1148,477 size=700x100
2026-12-02 15:51:13 UTC  CROP  P10 P10_c01.jpg scan_box=1260,531,1665,636 size=700x181
2026-12-02 15:51:13 UTC  CROP  P12 P12_c01.jpg scan_box=733,684,1143,749 size=700x111
2026-12-02 15:51:13 UTC  CROP  P16 P16_c01.jpg scan_box=510,944,1108,1024 size=700x94
2026-12-02 15:51:13 UTC  CROP  P18 P18_c01.jpg scan_box=619,1045,1200,1140 size=700x114
2026-12-02 15:51:13 UTC  CROP  P21 P21_c01.jpg scan_box=514,1210,1069,1332 size=700x154
2026-12-02 15:51:13 UTC  CROP  P23 P23_c01.jpg scan_box=864,1373,1184,1462 size=700x195
2026-12-02 15:51:14 UTC  CROP  P24 P24_c01.jpg scan_box=447,1517,949,1602 size=700x119
2026-12-02 15:51:14 UTC  CROP  P25 P25_c01.jpg scan_box=844,1536,1479,1617 size=700x89
2026-12-02 15:51:14 UTC  CROP  P26 P26_c01.jpg scan_box=871,1576,1490,1636 size=700x68
2026-12-02 15:51:14 UTC  CROP  P27 P27_c01.jpg scan_box=580,1608,1236,1676 size=700x73
2026-12-02 15:51:14 UTC  CROP  P28 P28_c01.jpg scan_box=848,1641,1413,1736 size=700x118
2026-12-02 15:51:14 UTC  CROP  P29 P29_c01.jpg scan_box=827,1703,1083,1790 size=700x238
2026-12-02 15:51:15 UTC  CROP  P31 P31_c01.jpg scan_box=600,1901,1065,1988 size=700x131
2026-12-02 15:51:15 UTC  CROP  P32 P32_c01.jpg scan_box=596,1980,713,2053 size=700x437
2026-12-02 15:51:15 UTC  CROP  P33 P33_c01.jpg scan_box=857,1971,1300,2052 size=700x128
2026-12-02 15:57:31 UTC  READINGS  places=21 letters=23 seen_sha256=38a4dd728fa8b59620a049226d9eb401ab63ba75e77cdd15d684adc737577f49
2026-12-02 16:00:58 UTC  CROP  P05 P05_c01.jpg scan_box=1483,207,1647,274 size=700x286
2026-12-02 16:00:58 UTC  CROP  P06 P06_c01.jpg scan_box=650,250,781,314 size=700x342
2026-12-02 16:00:58 UTC  CROP  P19 P19_c01.jpg scan_box=749,1136,1016,1242 size=700x278
2026-12-02 16:26:56 UTC  APPLY  places=21 changed=13 page_sha256=ae9a769d8ec88c11e486348c5947185dc452ccdfd3a7aea4bb1d02cb2a959a17 answers_sha256=1c060eca5144b62a2a13e33c1a105df6efecfee575e0c4c5b7ba424593a51e59 unknown_commands=0
2026-12-02 16:26:56 UTC  DONE  all conditions hold
2026-12-02 16:27:33 UTC  DONE  all conditions hold
```
