# How the run worked: Q80_02_80_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_02_80_008

Page: cote 80, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:30 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=20
2026-12-02 09:08:52 UTC  CROP  P04 P04_c01.jpg scan_box=905,157,1190,252 size=700x233
2026-12-02 09:08:52 UTC  CROP  P05 P05_c01.jpg scan_box=1075,245,1346,391 size=700x377
2026-12-02 09:08:53 UTC  CROP  P08 P08_c01.jpg scan_box=114,650,337,812 size=700x509
2026-12-02 09:08:53 UTC  CROP  P10 P10_c01.jpg scan_box=1025,731,1109,793 size=700x517
2026-12-02 09:08:53 UTC  CROP  P11 P11_c01.jpg scan_box=816,779,932,857 size=700x471
2026-12-02 09:08:53 UTC  CROP  P12 P12_c01.jpg scan_box=803,866,1011,960 size=700x316
2026-12-02 09:08:53 UTC  CROP  P13 P13_c01.jpg scan_box=764,1066,1022,1130 size=700x174
2026-12-02 09:08:53 UTC  CROP  P16 P16_c01.jpg scan_box=490,1296,817,1454 size=700x338
2026-12-02 09:08:54 UTC  CROP  P16 P16_c02.jpg scan_box=959,1301,1250,1427 size=700x303
2026-12-02 09:08:54 UTC  CROP  P20 P20_c01.jpg scan_box=594,2100,733,2202 size=700x514
2026-12-02 09:08:54 UTC  CROP  P20 P20_c02.jpg scan_box=817,2042,1139,2208 size=700x361
2026-12-02 09:08:54 UTC  CROP  P20 P20_c03.jpg scan_box=1193,2123,1499,2216 size=700x213
2026-12-02 09:08:54 UTC  CROP  P19 P19_c01.jpg scan_box=1130,1812,1280,1869 size=700x266
2026-12-02 09:09:46 UTC  READINGS  places=10 letters=20 seen_sha256=35104c1de97a7171a4bf97265cba01512fd9d07ad943f75ad12744df8f265cfa
2026-12-02 09:11:29 UTC  CROP  X01 X01_c01.jpg scan_box=749,163,848,260 size=700x686 on=G01
2026-12-02 09:11:29 UTC  CROP  X02 X02_c01.jpg scan_box=1041,1052,1153,1140 size=700x550 on=G04
2026-12-02 09:13:38 UTC  APPLY  places=10 changed=5 page_sha256=be3f15c7e470fd82a53bb2b39b386a24f73fac6a0f8e4bcd3a51716dd33fb9a9 answers_sha256=3b764f7b7f5bee4b718475590e12959d4a944af2b6bc5c7836294b5f8bd37692 unknown_commands=0
2026-12-02 09:13:38 UTC  DONE  all conditions hold
2026-12-02 09:51:44 UTC  DONE  all conditions hold
```
