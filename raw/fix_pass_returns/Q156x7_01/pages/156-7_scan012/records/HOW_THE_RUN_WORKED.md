# How the run worked: Q156x7_01_156-7_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_01_156-7_012

Page: cote 156-7, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 08:59:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:55:38 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=27
2026-12-03 08:56:46 UTC  CROP  P01 P01_c01.jpg scan_box=622,135,740,203 size=700x403
2026-12-03 08:56:46 UTC  CROP  P02 P02_c01.jpg scan_box=1273,204,1513,274 size=700x204
2026-12-03 08:56:46 UTC  CROP  P03 P03_c01.jpg scan_box=347,378,445,445 size=700x479
2026-12-03 08:56:46 UTC  CROP  P05 P05_c01.jpg scan_box=508,451,592,519 size=700x567
2026-12-03 08:56:46 UTC  CROP  P06 P06_c01.jpg scan_box=767,442,938,514 size=700x295
2026-12-03 08:56:47 UTC  CROP  P07 P07_c01.jpg scan_box=1197,397,1496,523 size=700x295
2026-12-03 08:56:47 UTC  CROP  P08 P08_c01.jpg scan_box=556,519,796,599 size=700x233
2026-12-03 08:56:47 UTC  CROP  P10 P10_c01.jpg scan_box=1084,538,1638,648 size=700x139
2026-12-03 08:56:47 UTC  CROP  P11 P11_c01.jpg scan_box=1191,637,1418,732 size=700x293
2026-12-03 08:56:47 UTC  CROP  P12 P12_c01.jpg scan_box=1516,634,1657,725 size=700x452
2026-12-03 08:56:47 UTC  CROP  P13 P13_c01.jpg scan_box=797,727,1442,822 size=700x103
2026-12-03 08:56:47 UTC  CROP  P14 P14_c01.jpg scan_box=356,884,1029,1060 size=700x183 on=G03
2026-12-03 08:56:48 UTC  CROP  P15 P15_c01.jpg scan_box=355,979,522,1077 size=700x411
2026-12-03 08:56:48 UTC  CROP  P16 P16_c01.jpg scan_box=1237,1026,1525,1134 size=700x262
2026-12-03 08:56:48 UTC  CROP  P17 P17_c01.jpg scan_box=448,1153,1035,1248 size=700x113
2026-12-03 08:56:48 UTC  CROP  P18 P18_c01.jpg scan_box=967,1184,1445,1301 size=700x171
2026-12-03 08:56:48 UTC  CROP  P19 P19_c01.jpg scan_box=1152,1231,1460,1292 size=700x139
2026-12-03 08:56:48 UTC  CROP  P21 P21_c01.jpg scan_box=557,1664,685,1737 size=700x399
2026-12-03 08:56:48 UTC  CROP  P24 P24_c01.jpg scan_box=927,2055,1206,2132 size=700x193
2026-12-03 08:56:49 UTC  CROP  P25 P25_c01.jpg scan_box=1163,2123,1488,2191 size=700x146
2026-12-03 08:56:49 UTC  CROP  P26 P26_c01.jpg scan_box=733,2273,906,2345 size=700x291
2026-12-03 08:56:49 UTC  CROP  P27 P27_c01.jpg scan_box=1320,2253,1602,2338 size=700x211
2026-12-03 08:57:42 UTC  READINGS  places=22 letters=39 seen_sha256=57f391a4a6825c564202862e6b70eda3a7e6e48a9444d1373cf48f4adc435896
2026-12-03 08:59:17 UTC  APPLY  places=22 changed=13 page_sha256=ec39c48c965fe23fcf2a5cae7a5a5163a73c6f8277fa9be421e6198ce2653f92 answers_sha256=9ea98db3b45335a39ae7108c152bbe0ffb82ff7d7a57d68938c723990ff245bd unknown_commands=0
2026-12-03 08:59:17 UTC  DONE  all conditions hold
```
