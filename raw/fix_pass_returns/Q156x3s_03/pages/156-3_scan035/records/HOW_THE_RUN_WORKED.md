# How the run worked: Q156x3s_03_156-3_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_03_156-3_035

Page: cote 156-3, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 16:28:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:04:05 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=23
2026-12-02 16:22:48 UTC  CROP  P02 P02_c01.jpg scan_box=1419,136,1553,225 size=700x465
2026-12-02 16:22:48 UTC  CROP  P04 P04_c01.jpg scan_box=884,232,1313,330 size=700x160
2026-12-02 16:22:49 UTC  CROP  P05 P05_c01.jpg scan_box=505,335,936,478 size=700x232
2026-12-02 16:22:49 UTC  CROP  P10 P10_c01.jpg scan_box=361,1189,973,1310 size=700x138
2026-12-02 16:22:49 UTC  CROP  P10 P10_c02.jpg scan_box=502,1200,616,1296 size=700x589
2026-12-02 16:22:49 UTC  CROP  P11 P11_c01.jpg scan_box=407,1301,578,1372 size=700x291
2026-12-02 16:22:49 UTC  CROP  P12 P12_c01.jpg scan_box=700,1327,850,1419 size=700x429
2026-12-02 16:22:49 UTC  CROP  P15 P15_c01.jpg scan_box=433,1511,673,1592 size=700x236
2026-12-02 16:22:50 UTC  CROP  P16 P16_c01.jpg scan_box=700,1500,910,1580 size=700x267
2026-12-02 16:22:50 UTC  CROP  P17 P17_c01.jpg scan_box=1388,1466,1649,1551 size=700x228
2026-12-02 16:22:50 UTC  CROP  P18 P18_c01.jpg scan_box=819,1667,1172,1744 size=700x153
2026-12-02 16:22:50 UTC  CROP  P19 P19_c01.jpg scan_box=299,1953,495,2036 size=700x296
2026-12-02 16:22:50 UTC  CROP  P20 P20_c01.jpg scan_box=783,1941,922,2008 size=700x337
2026-12-02 16:22:50 UTC  CROP  P21 P21_c01.jpg scan_box=297,2062,597,2150 size=700x205
2026-12-02 16:22:50 UTC  CROP  P22 P22_c01.jpg scan_box=576,2139,678,2216 size=700x528
2026-12-02 16:22:51 UTC  CROP  P23 P23_c01.jpg scan_box=879,2114,1415,2217 size=700x135
2026-12-02 16:23:45 UTC  READINGS  places=15 letters=25 seen_sha256=c3326de0d32805c6aad0299796275bcfcc4b5389528795a51e326f697b75d22e
2026-12-02 16:24:16 UTC  CROP  P23 P23_c02.jpg scan_box=909,2113,1376,2216 size=700x154
2026-12-02 16:24:16 UTC  CROP  X01 X01_c01.jpg scan_box=367,1690,589,1768 size=700x246 on=G04
2026-12-02 16:24:16 UTC  CROP  X02 X02_c01.jpg scan_box=784,1829,1028,1920 size=700x261 on=G04
2026-12-02 16:28:41 UTC  APPLY  places=15 changed=7 page_sha256=bdde3cc024429d6617665227a2a1ea3ddc3500c2989e1231b9e9befce16a3782 answers_sha256=ec44ea4f8ee608955b7cbb67cab8ce6c603867d2f534346101dac418115d365a unknown_commands=0
2026-12-02 16:28:41 UTC  DONE  all conditions hold
2026-12-02 16:28:45 UTC  DONE  all conditions hold
```
