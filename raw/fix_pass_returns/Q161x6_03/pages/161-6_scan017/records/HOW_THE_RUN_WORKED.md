# How the run worked: Q161x6_03_161-6_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_03_161-6_017

Page: cote 161-6, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:26:57 UTC  PLACES  places=19 pictures=3 his=0 placed_by_map=11
2026-12-02 09:28:14 UTC  CROP  P01 P01_c01.jpg scan_box=248,51,320,127 size=663x700
2026-12-02 09:28:14 UTC  CROP  P02 P02_c01.jpg scan_box=344,50,587,171 size=700x349
2026-12-02 09:28:14 UTC  CROP  P03 P03_c01.jpg scan_box=584,112,838,175 size=700x174
2026-12-02 09:28:15 UTC  CROP  P04 P04_c01.jpg scan_box=859,116,1058,172 size=700x197
2026-12-02 09:28:15 UTC  CROP  P05 P05_c01.jpg scan_box=1109,401,1216,489 size=700x576
2026-12-02 09:28:15 UTC  CROP  P06 P06_c01.jpg scan_box=981,407,1126,494 size=700x420
2026-12-02 09:28:15 UTC  CROP  P07 P07_c01.jpg scan_box=997,419,1076,498 size=700x700
2026-12-02 09:28:15 UTC  CROP  P08 P08_c01.jpg scan_box=1137,142,1211,224 size=632x700
2026-12-02 09:28:15 UTC  CROP  P09 P09_c01.jpg scan_box=1299,154,1701,217 size=700x110
2026-12-02 09:28:15 UTC  CROP  P10 P10_c01.jpg scan_box=1294,195,1600,244 size=700x112
2026-12-02 09:28:16 UTC  CROP  P11 P11_c01.jpg scan_box=1324,224,1546,275 size=700x161
2026-12-02 09:28:16 UTC  CROP  P12 P12_c01.jpg scan_box=1427,324,1592,381 size=700x242
2026-12-02 09:28:16 UTC  CROP  P13 P13_c01.jpg scan_box=1227,380,1697,487 size=700x159
2026-12-02 09:28:16 UTC  CROP  P13 P13_c02.jpg scan_box=1513,457,1684,520 size=700x258
2026-12-02 09:28:16 UTC  CROP  P15 P15_c01.jpg scan_box=1037,576,1222,647 size=700x269 on=G02
2026-12-02 09:28:16 UTC  CROP  P16 P16_c01.jpg scan_box=776,624,902,692 size=700x378 on=page.jpg
2026-12-02 09:28:16 UTC  CROP  P17 P17_c01.jpg scan_box=782,619,899,692 size=700x437 on=page.jpg
2026-12-02 09:28:17 UTC  CROP  P18 P18_c01.jpg scan_box=1048,518,1193,578 size=700x290 on=G02
2026-12-02 09:28:17 UTC  CROP  P19 P19_c01.jpg scan_box=1075,663,1335,728 size=700x175 on=page.jpg
2026-12-02 09:28:17 UTC  CROP  P20 P20_c01.jpg scan_box=33,435,251,1015 size=263x700 on=page.jpg
2026-12-02 09:29:20 UTC  READINGS  places=19 letters=37 seen_sha256=4a025b87b14a3f1d21c99c9c3174aa053d12c1578ad2e0349e77995a83950813
2026-12-02 09:29:47 UTC  CROP  P20 P20_c02.jpg scan_box=1013,49,1385,135 size=700x162 on=G01
2026-12-02 09:29:47 UTC  CROP  X01 X01_c01.jpg scan_box=434,532,861,594 size=700x102 on=G02
2026-12-02 09:31:14 UTC  APPLY  places=19 changed=11 page_sha256=4b59d091b9975220bbf611db2ae7c20fffdd2fbb9a6de85054fa5ab0dd68da84 answers_sha256=28ab0eaaace33689ced58c4c74391dd08fc7e9721a2221571662f1d458cd213a unknown_commands=0
2026-12-02 09:31:14 UTC  DONE  all conditions hold
2026-12-02 09:47:27 UTC  APPLY  places=19 changed=11 page_sha256=4b59d091b9975220bbf611db2ae7c20fffdd2fbb9a6de85054fa5ab0dd68da84 answers_sha256=28ab0eaaace33689ced58c4c74391dd08fc7e9721a2221571662f1d458cd213a unknown_commands=0
2026-12-02 09:47:27 UTC  DONE  all conditions hold
2026-12-02 09:48:37 UTC  DONE  all conditions hold
```
