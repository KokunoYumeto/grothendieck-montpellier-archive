# How the run worked: Q91_15_91_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_15_91_109

Page: cote 91, scan 109. Written by tools/done.py from out/progress.log, 2026-12-02 09:45:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:15:40 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=31
2026-12-02 09:16:51 UTC  CROP  P01 P01_c01.jpg scan_box=325,631,663,722 size=700x188
2026-12-02 09:16:51 UTC  CROP  P04 P04_c01.jpg scan_box=663,1012,1387,1077 size=700x63
2026-12-02 09:16:52 UTC  CROP  P05 P05_c01.jpg scan_box=776,1070,976,1133 size=700x220
2026-12-02 09:16:52 UTC  CROP  P09 P09_c01.jpg scan_box=859,1280,946,1334 size=700x434 on=G02
2026-12-02 09:16:52 UTC  CROP  P11 P11_c01.jpg scan_box=776,1381,1281,1466 size=700x118
2026-12-02 09:16:52 UTC  CROP  P13 P13_c01.jpg scan_box=773,1443,1055,1526 size=700x206
2026-12-02 09:16:52 UTC  CROP  P14 P14_c01.jpg scan_box=986,1472,1117,1543 size=700x379
2026-12-02 09:16:52 UTC  CROP  P15 P15_c01.jpg scan_box=1307,1478,1619,1543 size=700x146
2026-12-02 09:16:52 UTC  CROP  P17 P17_c01.jpg scan_box=1407,1629,1517,1684 size=700x350
2026-12-02 09:16:53 UTC  CROP  P18 P18_c01.jpg scan_box=857,1687,1066,1753 size=700x221
2026-12-02 09:16:53 UTC  CROP  P19 P19_c01.jpg scan_box=781,1768,951,1832 size=700x264
2026-12-02 09:16:53 UTC  CROP  P20 P20_c01.jpg scan_box=1062,1753,1239,1818 size=700x257
2026-12-02 09:16:53 UTC  CROP  P21 P21_c01.jpg scan_box=1234,1730,1376,1815 size=700x419
2026-12-02 09:16:53 UTC  CROP  P23 P23_c01.jpg scan_box=860,1906,940,1963 size=700x499
2026-12-02 09:16:53 UTC  CROP  P28 P28_c01.jpg scan_box=817,1998,1090,2063 size=700x167
2026-12-02 09:16:53 UTC  CROP  P32 P32_c01.jpg scan_box=39,1516,453,1842 size=700x551 on=G03
2026-12-02 09:16:54 UTC  CROP  P33 P33_c01.jpg scan_box=229,1768,712,1979 size=700x306 on=G04
2026-12-02 09:16:54 UTC  CROP  P34 P34_c01.jpg scan_box=318,1985,1084,2137 size=700x139 on=G04
2026-12-02 09:17:48 UTC  READINGS  places=18 letters=35 seen_sha256=1d13c44463e93253119ee68ef54494fcc998b2052e523f7d9afe99402054c777
2026-12-02 09:19:08 UTC  CROP  P19 P19_c02.jpg scan_box=497,1758,958,1833 size=700x114 on=G04
2026-12-02 09:19:08 UTC  CROP  P34 P34_c02.jpg scan_box=233,1842,648,1969 size=700x214 on=G04
2026-12-02 09:19:08 UTC  CROP  P11 P11_c02.jpg scan_box=1322,1393,1662,1493 size=700x206 on=G02
2026-12-02 09:21:31 UTC  APPLY  places=18 changed=15 page_sha256=b38db20a768f112cbbf37fa532d61b0d126a37940535f1938aad6d81a4e4def2 answers_sha256=a17aa4cbb4e9ac1aa8bce2677274e5d74f89031ab2c0cc71a49a63d83361ee60 unknown_commands=0
2026-12-02 09:21:32 UTC  DONE  all conditions hold
2026-12-02 09:44:41 UTC  APPLY  places=18 changed=15 page_sha256=a8e0916b19802798d17d674e08a45116d6730f1d1930d2aaec110a184588ea7d answers_sha256=b40227c1a1fd77370ee99d9437dc2ce13aa41d2a2de8215f17b0f4296823b3db unknown_commands=0
2026-12-02 09:44:42 UTC  DONE  all conditions hold
2026-12-02 09:45:58 UTC  DONE  all conditions hold
```
