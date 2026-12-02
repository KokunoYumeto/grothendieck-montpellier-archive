# How the run worked: Q19_06_19_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_06_19_032

Page: cote 19, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:26 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=10
2026-12-02 08:32:24 UTC  CROP  P01 P01_c01.jpg scan_box=1334,360,1576,434 size=700x214
2026-12-02 08:32:24 UTC  CROP  P02 P02_c01.jpg scan_box=559,473,838,567 size=700x236
2026-12-02 08:32:25 UTC  CROP  P03 P03_c01.jpg scan_box=888,730,1201,795 size=700x145
2026-12-02 08:32:25 UTC  CROP  P04 P04_c01.jpg scan_box=759,805,1073,906 size=700x225
2026-12-02 08:32:25 UTC  CROP  P04 P04_c02.jpg scan_box=852,881,1067,953 size=700x234
2026-12-02 08:32:25 UTC  CROP  P05 P05_c01.jpg scan_box=731,920,919,988 size=700x253
2026-12-02 08:32:25 UTC  CROP  P06 P06_c01.jpg scan_box=365,1049,656,1108 size=700x142
2026-12-02 08:32:26 UTC  CROP  P07 P07_c01.jpg scan_box=804,1261,1103,1352 size=700x213
2026-12-02 08:32:26 UTC  CROP  P07 P07_c02.jpg scan_box=1137,1245,1577,1317 size=700x115
2026-12-02 08:32:26 UTC  CROP  P08 P08_c01.jpg scan_box=578,1440,851,1536 size=700x246
2026-12-02 08:32:26 UTC  CROP  P09 P09_c01.jpg scan_box=930,1667,1189,1772 size=700x284
2026-12-02 08:32:27 UTC  CROP  P10 P10_c01.jpg scan_box=700,1886,1324,2013 size=700x142
2026-12-02 08:32:27 UTC  CROP  P10 P10_c02.jpg scan_box=672,2075,921,2142 size=700x188
2026-12-02 08:32:27 UTC  CROP  P11 P11_c01.jpg scan_box=45,720,441,1008 size=700x509 on=G02
2026-12-02 08:32:51 UTC  CROP  P04 P04_c03.jpg scan_box=1418,866,1560,936 size=700x345
2026-12-02 08:32:51 UTC  CROP  P10 P10_c03.jpg scan_box=1373,1894,1665,1987 size=700x223
2026-12-02 08:33:24 UTC  READINGS  places=11 letters=22 seen_sha256=2798db8249f518aca2fb941c7632667afe5a86cb4b3326680ad60b20f37a657e
2026-12-02 08:35:19 UTC  APPLY  places=11 changed=4 page_sha256=8b51d1a75bae5f9bbb9051f316f41f8877297dc138abfe465f5acc88fcc40efa answers_sha256=9653311ecb1819b795fb83b25b94454867545b8d6e3483a738468631ce5104eb unknown_commands=0
2026-12-02 08:35:19 UTC  DONE  all conditions hold
2026-12-02 08:53:56 UTC  DONE  all conditions hold
```
