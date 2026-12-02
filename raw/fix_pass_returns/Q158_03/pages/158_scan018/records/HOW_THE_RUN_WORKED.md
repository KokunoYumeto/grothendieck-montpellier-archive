# How the run worked: Q158_03_158_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_03_158_018

Page: cote 158, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:18:23 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=15
2026-12-02 12:20:40 UTC  CROP  P01 P01_c01.jpg scan_box=198,61,277,145 size=658x700
2026-12-02 12:20:40 UTC  CROP  P02 P02_c01.jpg scan_box=656,133,861,208 size=700x256
2026-12-02 12:20:41 UTC  CROP  P03 P03_c01.jpg scan_box=342,317,573,391 size=700x224
2026-12-02 12:20:41 UTC  CROP  P05 P05_c01.jpg scan_box=1220,494,1312,575 size=700x616
2026-12-02 12:20:41 UTC  CROP  P06 P06_c01.jpg scan_box=608,581,707,644 size=700x445
2026-12-02 12:20:41 UTC  CROP  P08 P08_c01.jpg scan_box=1232,633,1338,703 size=700x462
2026-12-02 12:20:41 UTC  CROP  P09 P09_c01.jpg scan_box=558,698,818,774 size=700x205
2026-12-02 12:20:42 UTC  CROP  P10 P10_c01.jpg scan_box=111,641,469,708 size=700x131 on=G03
2026-12-02 12:20:42 UTC  CROP  P11 P11_c01.jpg scan_box=722,844,994,925 size=700x208
2026-12-02 12:20:42 UTC  CROP  P11 P11_c02.jpg scan_box=946,909,1250,1005 size=700x221
2026-12-02 12:20:42 UTC  CROP  P13 P13_c01.jpg scan_box=505,1470,733,1569 size=700x304
2026-12-02 12:20:42 UTC  CROP  P14 P14_c01.jpg scan_box=577,1719,803,1817 size=700x304
2026-12-02 12:20:42 UTC  CROP  P14 P14_c02.jpg scan_box=798,1718,974,1855 size=700x545
2026-12-02 12:20:43 UTC  CROP  P15 P15_c01.jpg scan_box=350,1880,780,1961 size=700x132
2026-12-02 12:20:43 UTC  CROP  P15 P15_c02.jpg scan_box=1190,1874,1449,1967 size=700x251
2026-12-02 12:22:29 UTC  READINGS  places=13 letters=26 seen_sha256=cb7b1fe60b6945816ef51eaceaecb50f5d6824adc30729d1b76f2d5b4647a163
2026-12-02 12:24:07 UTC  CROP  P14 P14_c03.jpg scan_box=1066,1728,1175,1788 size=700x385
2026-12-02 12:42:10 UTC  APPLY  places=13 changed=4 page_sha256=c1654de0f3c35bbdf04ff32233bab8c3a94a0aa9939cdc807ef2607a04d04c01 answers_sha256=09b1814d033ef7e233bcae0f87a5f96cb14511ba5201f3959628e716ed65a812 unknown_commands=0
2026-12-02 12:42:11 UTC  DONE  all conditions hold
2026-12-02 12:44:42 UTC  DONE  all conditions hold
```
