# KOBC 2026 출력(_출) — 판 안 그림만 굳히고 글자·로고는 벡터로 (2026-11-18 ASURA님 승인 방식)
1. kobc_out_lib.jsx 의 PANELS 에 판(클립 경로 크기·위치 mm, 실물 ppi)을 적는다. 큰 판(7m 이상) 72ppi, 작은 판 150ppi.
2. kobc_out1.jsx: 사본에서 판 밖 개체 + 판 안 글자·이름 '로고'/'세로 타이틀'·여유표시를 숨기고 PDF 호환 저장(r_*.ai) + 판 위치 tsv.
3. render.py: pymupdf 로 판 영역만 CMYK TIFF(Japan Color 2001, dpi=ppi×10). COLORDODGE·불투명도도 그대로 나왔다. 7200mm@72ppi 18MB/18초.
4. kobc_out2.jsx: 비교 jpg → 판 안 숨겼던 것만 남기고 지움 → TIFF 넣기 → 판 위 최상위 로고는 판 묶음으로 → 글자깨기 → 검사 → CS6(Illustrator(R) 16.0) + _출.jpg.
5. cmp.py: 원본/출력 jpg 차이. 덩어리는 글자 윤곽·72ppi 가는 선 가장자리뿐이어야 한다.
함정: placedItems.add→embed 한 그림이 그 묶음 밖에 생길 수 있다 → doc.rasterItems 전후 비교로 찾아 move. 판 안에서 지운 그림 수만큼 래스터 기대치를 빼야 검사가 맞다.
