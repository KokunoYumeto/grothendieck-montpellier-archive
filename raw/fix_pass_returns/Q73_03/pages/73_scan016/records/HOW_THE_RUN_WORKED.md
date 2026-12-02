# How the run worked: Q73_03_73_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_03_73_016

Page: cote 73, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:18:13 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=10
2026-12-02 12:19:13 UTC  CROP  P02 P02_c01.jpg scan_box=64,358,706,472 size=700x124
2026-12-02 12:19:14 UTC  CROP  P03 P03_c01.jpg scan_box=500,466,727,599 size=700x410
2026-12-02 12:19:14 UTC  CROP  P05 P05_c01.jpg scan_box=1282,816,1529,889 size=700x207
2026-12-02 12:19:14 UTC  CROP  P06 P06_c01.jpg scan_box=988,988,1308,1078 size=700x197
2026-12-02 12:19:14 UTC  CROP  P07 P07_c01.jpg scan_box=158,1499,466,1726 size=700x516
2026-12-02 12:19:14 UTC  CROP  P08 P08_c01.jpg scan_box=390,1737,836,1850 size=700x177
2026-12-02 12:19:14 UTC  CROP  P09 P09_c01.jpg scan_box=30,1862,291,2005 size=700x384
2026-12-02 12:19:15 UTC  CROP  P10 P10_c01.jpg scan_box=398,2069,981,2156 size=700x104
2026-12-02 12:19:15 UTC  CROP  P11 P11_c01.jpg scan_box=1202,1879,1671,2102 size=700x333 on=G04
2026-12-02 12:20:15 UTC  READINGS  places=9 letters=18 seen_sha256=c959849504b8409c0a2e549941d217a48a200feb1b473946f84798214e21fd4e
2026-12-02 12:21:29 UTC  CROP  P03 P03_c02.jpg scan_box=275,500,381,589 size=700x588
2026-12-02 12:21:29 UTC  CROP  P05 P05_c02.jpg scan_box=1366,818,1455,872 size=700x425
2026-12-02 12:22:28 UTC  CROP  P03 P03_c03.jpg scan_box=925,463,1057,611 size=624x700
2026-12-02 12:23:51 UTC  APPLY  places=9 changed=3 page_sha256=981c5b4e3fc6242c5022b217f86f28e3051343352f9391084aeecf37b54393cd answers_sha256=b7d51d788320bd75782935adc0147f539a80108012d428100ff3cccab358077f unknown_commands=1
2026-12-02 12:23:51 UTC  DONE  all conditions hold
2026-12-02 12:24:38 UTC  APPLY  places=9 changed=3 page_sha256=1181fd5bac58c98a2405f924529878b17a39f2593dc72d8dd68ddbe4b8dd1096 answers_sha256=a37ea54ec24379114d09b314c7fb54528cd093a0581ae6d59a0b471fecf5de55 unknown_commands=0
2026-12-02 12:24:38 UTC  DONE  all conditions hold
2026-12-02 12:51:29 UTC  DONE  all conditions hold
```
