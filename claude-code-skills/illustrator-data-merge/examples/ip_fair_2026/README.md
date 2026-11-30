# 2026 대한민국 지식재산대전 기본부스 간판 — 실제 작업 스크립트 (2026-11-23)

결과: `X:\[09.22. 10시] 2026 대한민국 지식재산대전\실행\07 3D\발주\원본\간판\`
A 160장(3파일) · B 60장(1파일) · C 256장(5파일) · D 5장(1파일). 요청서 `Z:\…\00. 디자인요청서\(1121) 기업간판 요청서-전체`.
작업 폴더(CSV·로고 TIFF·틀): `G:\내 드라이브\AI-작업기록\claude\2026-11-23_지식재산대전_간판\`. 일러용 짧은 경로 `C:\ip26\`.

| 순서 | 파일 | 하는 일 | 일러 |
|---|---|---|---|
| 1 | prep.py | 요청서 엑셀 3탭 → 간판 한 장당 한 줄 CSV(번호 차례대로·부스 경계에서 약 50~60장씩 파일 분할) + 로고 CMYK TIFF(`--logos <대만 VI pdf>`) | 아니오 |
| 2 | probe.jsx | 틀 사본·작년 D 파일 구조 덤프(대지·묶음·글자·글꼴·색) | 예(읽기만) |
| 3 | make_tpl.jsx | 올해 틀 사본 → 틀 7종(틀_A·틀_A_국문·틀_A_로고·틀_B·틀_B_로고·틀_C·틀_C_로고만) + 위 검정 번호 라벨 | 예 |
| 4 | run_fill.jsx | `C:/ip26/job.txt`("CSV|이름|제목" 줄마다) → 채우기·덤프·묶음 제목·jpg | 예 |
| 5 | make_D.jsx | 작년 D 파일 → 연도 2026 글자·올해 틀 치수(바미싱 100mm)·D-1~D-4 재구성·켈지 연도 | 예 |
| 6 | add_keldi.jsx | 파일마다 구역 켈지 + 그레이켈지 라벨(간판 장수 EA) | 예 |
| 7 | audit.jsx | 전수 측정: 이름 글자·로고의 흰 판 기준 위치·크기·줄 수 → C:/ip26/audit.tsv | 예(읽기만) |

| 출력(_출) | render_ad.py → build_out_ad.jsx(job.txt 파일마다) → chk_out.py·cmp.py | pymupdf 클리핑 상자로 72ppi CMYK 그림, 일러는 조립·글자깨기·CS6 저장만 (2026-11-25 A·D 먼저) |
| 고객 수량 정정 | prep.py `SIGNS.update({...})`(배치도 계산보다 우선) → job.txt 그 파일 한 줄 → run_fill → **keldi_total.txt 구역 합계 고침** → keldi_one·recolor 를 그 파일만(정규식 바꾼 임시본·recolor_list.txt) → audit_all 그 파일만 이전 audit.tsv 와 대조 → 백업·X: 납품 → merge_confirm | 2026-11-26 B37·38·42 2장(B 57→59, 켈지 59EA) |
| 출력 그룹·보기 | regroup_out.jsx(rgFix·rgFitView, build_out_ad 가 불러 씀) → audit_out.jsx·per_sign.py 검수 | 2026-11-25 '그룹핑 다시'·'가운데 딱 뜨게' |
