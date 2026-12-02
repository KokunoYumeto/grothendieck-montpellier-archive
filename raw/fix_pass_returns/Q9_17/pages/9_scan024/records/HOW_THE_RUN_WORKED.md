# How the run worked: Q9_17_9_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_17_9_024

Page: cote 9, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:46:26 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=16
2026-12-02 12:48:58 UTC  CROP  P01 P01_c01.jpg scan_box=509,168,795,275 size=700x262
2026-12-02 12:48:58 UTC  CROP  P01 P01_c02.jpg scan_box=870,160,1271,260 size=700x175
2026-12-02 12:48:58 UTC  CROP  P03 P03_c01.jpg scan_box=385,361,526,449 size=700x437
2026-12-02 12:48:59 UTC  CROP  P04 P04_c01.jpg scan_box=573,402,957,514 size=700x204
2026-12-02 12:48:59 UTC  CROP  P04 P04_c02.jpg scan_box=960,410,1390,525 size=700x187
2026-12-02 12:48:59 UTC  CROP  P05 P05_c01.jpg scan_box=469,535,1047,622 size=700x105
2026-12-02 12:48:59 UTC  CROP  P06 P06_c01.jpg scan_box=611,825,902,900 size=700x180
2026-12-02 12:49:00 UTC  CROP  P07 P07_c01.jpg scan_box=1102,801,1632,900 size=700x131
2026-12-02 12:49:00 UTC  CROP  P08 P08_c01.jpg scan_box=276,936,737,1022 size=700x131
2026-12-02 12:49:00 UTC  CROP  P08 P08_c02.jpg scan_box=737,897,1071,1017 size=700x251
2026-12-02 12:49:00 UTC  CROP  P11 P11_c01.jpg scan_box=675,1200,1086,1316 size=700x198
2026-12-02 12:49:01 UTC  CROP  P11 P11_c02.jpg scan_box=1089,1199,1606,1305 size=700x144
2026-12-02 12:49:01 UTC  CROP  P12 P12_c01.jpg scan_box=675,1346,1154,1504 size=700x231
2026-12-02 12:49:01 UTC  CROP  P13 P13_c01.jpg scan_box=1208,1348,1485,1455 size=700x270
2026-12-02 12:49:01 UTC  CROP  P13 P13_c02.jpg scan_box=1472,1329,1667,1520 size=700x686 on=page.jpg
2026-12-02 12:49:02 UTC  CROP  P15 P15_c01.jpg scan_box=346,1635,909,1753 size=700x147
2026-12-02 12:49:02 UTC  CROP  P16 P16_c01.jpg scan_box=515,1889,1101,2031 size=700x170
2026-12-02 12:50:40 UTC  READINGS  places=12 letters=24 seen_sha256=6f3be361f5182594777fc95c2a3f02744502f9989a5abe80007bc7856827849c
2026-12-02 12:52:44 UTC  CROP  P13 P13_c03.jpg scan_box=1407,1376,1485,1427 size=700x458
2026-12-02 12:52:45 UTC  CROP  P16 P16_c02.jpg scan_box=1482,2053,1657,2131 size=700x312
2026-12-02 12:52:45 UTC  CROP  P11 P11_c03.jpg scan_box=758,1136,1005,1201 size=700x184
2026-12-02 12:55:00 UTC  APPLY  places=12 changed=7 page_sha256=5fdca1b5ea5879380a67def1e545527e9bbf82192a7e20667d618a8237bd4d79 answers_sha256=5bb8b8d2527278f4732c5bec2742e5e53baddf30cb34aa23c1cf0ac386bbebc1 unknown_commands=0
2026-12-02 12:55:01 UTC  DONE  all conditions hold
2026-12-02 13:08:35 UTC  DONE  all conditions hold
```
