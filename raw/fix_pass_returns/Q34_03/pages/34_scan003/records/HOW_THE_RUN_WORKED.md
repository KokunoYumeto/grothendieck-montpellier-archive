# How the run worked: Q34_03_34_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q34_03_34_003

Page: cote 34, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:23:32 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=28
2026-12-02 11:24:58 UTC  CROP  P02 P02_c01.jpg scan_box=684,21,1161,91 size=700x103
2026-12-02 11:24:59 UTC  CROP  P04 P04_c01.jpg scan_box=122,174,251,256 size=700x445
2026-12-02 11:24:59 UTC  CROP  P05 P05_c01.jpg scan_box=627,193,726,241 size=700x339
2026-12-02 11:25:00 UTC  CROP  P06 P06_c01.jpg scan_box=449,241,603,336 size=700x432
2026-12-02 11:25:00 UTC  CROP  P06 P06_c02.jpg scan_box=639,237,820,330 size=700x360
2026-12-02 11:25:01 UTC  CROP  P07 P07_c01.jpg scan_box=799,301,869,365 size=700x640
2026-12-02 11:25:02 UTC  CROP  P08 P08_c01.jpg scan_box=1129,305,1194,354 size=700x528
2026-12-02 11:25:02 UTC  CROP  P09 P09_c01.jpg scan_box=1468,300,1598,358 size=700x312
2026-12-02 11:25:03 UTC  CROP  P10 P10_c01.jpg scan_box=199,453,313,515 size=700x381
2026-12-02 11:25:03 UTC  CROP  P14 P14_c01.jpg scan_box=732,553,1342,687 size=700x154
2026-12-02 11:25:04 UTC  CROP  P15 P15_c01.jpg scan_box=225,1024,387,1069 size=700x194
2026-12-02 11:25:05 UTC  CROP  P19 P19_c01.jpg scan_box=582,1351,684,1422 size=700x487
2026-12-02 11:25:05 UTC  CROP  P24 P24_c01.jpg scan_box=924,1616,1098,1747 size=700x527
2026-12-02 11:25:06 UTC  CROP  P24 P24_c02.jpg scan_box=1312,1632,1463,1702 size=700x325
2026-12-02 11:25:07 UTC  CROP  P26 P26_c01.jpg scan_box=1223,1720,1579,1795 size=700x147
2026-12-02 11:26:21 UTC  READINGS  places=13 letters=25 seen_sha256=5f5336077722fe6d00f4df36986abde832a3c99b3bd62cb47e78b06d2d557eb7
2026-12-02 11:27:44 UTC  CROP  X01 X01_c01.jpg scan_box=441,20,651,91 size=700x237 on=G01
2026-12-02 11:27:44 UTC  CROP  X02 X02_c01.jpg scan_box=352,181,410,244 size=644x700 on=G01
2026-12-02 11:29:54 UTC  APPLY  places=13 changed=11 page_sha256=ccdcd42eb4e31f0d4a7d2d74e1958f8bd05ea91c2f4eb6d4475362c968874274 answers_sha256=b8ef3e8a7766c0878dc66f60805e9d1eb795ae601ac671f249a3b4f9665f33fd unknown_commands=0
2026-12-02 11:29:55 UTC  DONE  all conditions hold
2026-12-02 12:13:41 UTC  DONE  all conditions hold
```
