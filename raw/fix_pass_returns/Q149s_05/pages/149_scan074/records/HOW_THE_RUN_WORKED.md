# How the run worked: Q149s_05_149_074

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_05_149_074

Page: cote 149, scan 74. Written by tools/done.py from out/progress.log, 2026-12-02 15:52:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:47:35 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=15
2026-12-02 15:48:37 UTC  CROP  P05 P05_c01.jpg scan_box=555,951,690,1051 size=700x519
2026-12-02 15:48:38 UTC  CROP  P06 P06_c01.jpg scan_box=890,944,991,1029 size=700x589
2026-12-02 15:48:38 UTC  CROP  P11 P11_c01.jpg scan_box=1063,1652,1645,1756 size=700x125
2026-12-02 15:48:38 UTC  CROP  P11 P11_c02.jpg scan_box=491,1766,1090,1907 size=700x165
2026-12-02 15:48:39 UTC  CROP  P15 P15_c01.jpg scan_box=647,2228,780,2312 size=700x442
2026-12-02 15:48:39 UTC  CROP  P17 P17_c01.jpg scan_box=18,1093,338,1601 size=441x700
2026-12-02 15:48:40 UTC  CROP  X01 X01_c01.jpg scan_box=325,174,452,296 size=700x672 on=G01
2026-12-02 15:48:40 UTC  CROP  X02 X02_c01.jpg scan_box=634,1886,971,1985 size=700x206 on=G04
2026-12-02 15:49:31 UTC  READINGS  places=6 letters=7 seen_sha256=f7d8f8b275a7930a6da88dae2ec4ab4819fa663ba749cbe89af4ea9061d8093c
2026-12-02 15:51:22 UTC  CROP  P09 P09_c01.jpg scan_box=316,1568,998,1719 size=700x155 on=G03
2026-12-02 15:52:48 UTC  APPLY  places=6 changed=5 page_sha256=6c9724a14fd4d1df77964e4e50ba4ec063a968e2875648cb5ea305f5f9587f57 answers_sha256=488486a8223f96f7f7f3cdf4ca76e94426841dc0ccf1e7065710afcc7bc417b6 unknown_commands=0
2026-12-02 15:52:49 UTC  DONE  all conditions hold
```
