# How the run worked: Q33_04_33_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_04_33_070

Page: cote 33, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 12:10:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:56 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=19
2026-12-02 11:50:47 UTC  CROP  P01 P01_c01.jpg scan_box=1064,77,1486,171 size=700x156
2026-12-02 11:50:47 UTC  CROP  P02 P02_c01.jpg scan_box=233,168,496,264 size=700x256
2026-12-02 11:50:47 UTC  CROP  P03 P03_c01.jpg scan_box=1139,157,1305,240 size=700x350
2026-12-02 11:50:48 UTC  CROP  P05 P05_c01.jpg scan_box=1008,256,1189,355 size=700x383
2026-12-02 11:50:48 UTC  CROP  P05 P05_c02.jpg scan_box=1262,262,1603,362 size=700x205
2026-12-02 11:50:48 UTC  CROP  P07 P07_c01.jpg scan_box=240,519,329,599 size=700x629
2026-12-02 11:50:48 UTC  CROP  P08 P08_c01.jpg scan_box=802,513,1122,602 size=700x195
2026-12-02 11:50:48 UTC  CROP  P09 P09_c01.jpg scan_box=1142,863,1297,939 size=700x343
2026-12-02 11:50:48 UTC  CROP  P10 P10_c01.jpg scan_box=712,997,855,1081 size=700x411
2026-12-02 11:50:49 UTC  CROP  P11 P11_c01.jpg scan_box=1080,961,1387,1047 size=700x196
2026-12-02 11:50:49 UTC  CROP  P12 P12_c01.jpg scan_box=654,1182,853,1257 size=700x264
2026-12-02 11:50:49 UTC  CROP  P13 P13_c01.jpg scan_box=1178,1494,1304,1625 size=673x700
2026-12-02 11:50:49 UTC  CROP  P15 P15_c01.jpg scan_box=1329,1689,1658,1793 size=700x221
2026-12-02 11:50:49 UTC  CROP  P16 P16_c01.jpg scan_box=533,1853,900,1959 size=700x202
2026-12-02 11:50:49 UTC  CROP  P17 P17_c01.jpg scan_box=272,1973,509,2085 size=700x331
2026-12-02 11:50:50 UTC  CROP  P18 P18_c01.jpg scan_box=1448,1912,1641,2017 size=700x381
2026-12-02 11:50:50 UTC  CROP  P19 P19_c01.jpg scan_box=559,2140,775,2199 size=700x191
2026-12-02 11:50:50 UTC  CROP  X01 X01_c01.jpg scan_box=455,261,669,358 size=700x317 on=G01
2026-12-02 11:51:58 UTC  READINGS  places=16 letters=32 seen_sha256=c2832ef028577a4d82452ca6388a730e1b91c8749e0c12fe9286ffcf01cd87a0
2026-12-02 11:52:56 UTC  CROP  P13 P13_c02.jpg scan_box=1240,1493,1300,1574 size=519x700
2026-12-02 11:53:57 UTC  APPLY  places=16 changed=7 page_sha256=8ffceddaabb753502964b783bb2b6145145b61f70f1fffc709ba29959038dc07 answers_sha256=f7b5ae1c66f5556b4f6733564d1f4a179c5d5f3ff3dcce4dfe9dacb7d34b77e5 unknown_commands=0
2026-12-02 11:53:57 UTC  DONE  all conditions hold
2026-12-02 12:10:42 UTC  DONE  all conditions hold
```
