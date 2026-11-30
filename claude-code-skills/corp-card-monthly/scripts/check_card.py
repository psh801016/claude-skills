"""법인카드 월 정리 결과 점검. 성공 토큰 CARD_CHECK_OK 없이는 회사 파일에 덮어쓰지 않는다.
사고 배경(2026-11-25): 번호 칸을 그림이 덮어 '번호 없잖아' 반려 — 저장된 앵커 기준으로 가림 여부를 잰다.
사용: python check_card.py <사본.xlsx> <기대합계> [이전 그림 수]
"""
import sys, openpyxl

def check(path, expect_total, prev_imgs=None, owner='박성환', card_tail='4034'):
    wb = openpyxl.load_workbook(path)
    ws, rs = wb['01'], wb['영수증']
    mine = [r for r in range(4, ws.max_row + 1)
            if ws.cell(r, 2).value and card_tail in str(ws.cell(r, 7).value or '') and ws.cell(r, 17).value == owner]
    total = sum(ws.cell(r, 8).value or 0 for r in mine)
    errs = []
    if total != expect_total:
        errs.append(f'합계 {total} != 승인전표 합계 {expect_total}')
    seqs = {str(ws.cell(r, 1).value) for r in mine}
    labels = {}
    for row in rs.iter_rows():
        for c in row:
            if c.value is not None and str(c.value) in seqs:
                labels[str(c.value)] = (c.row - 1, c.column - 1, c.font.color.rgb if c.font.color else None)
    for s in seqs - set(labels):
        errs.append(f'영수증 번호 없음: {s}')
    for s, (r0, c0, rgb) in labels.items():
        if rgb not in ('FFFF0000',):
            errs.append(f'{s} 번호가 빨간색 아님')
        for im in rs._images:
            f, t = im.anchor._from, getattr(im.anchor, 'to', None)
            if t is not None:
                tr, tc = t.row, t.col
            else:  # 한 칸 앵커: 크기(EMU)로 덮는 범위 추정(행 15pt=190500, 열 64px=609600)
                ext = getattr(im.anchor, 'ext', None)
                cy, cx = (ext.height, ext.width) if ext is not None else (0, 0)
                tr, tc = f.row + int(cy // 190500), f.col + int(cx // 609600)
            if f.row <= r0 <= tr and f.col <= c0 <= tc:
                errs.append(f'{s} 번호를 그림이 덮음')
    if prev_imgs is not None and len(rs._images) < prev_imgs:
        errs.append(f'그림 수 줄어듦 {len(rs._images)} < {prev_imgs}')
    print(f'rows={len(mine)} total={total} imgs={len(rs._images)}')
    for e in errs:
        print('ERR', e)
    print('CARD_CHECK_OK' if not errs else 'CARD_CHECK_FAIL')
    return not errs

if __name__ == '__main__':
    ok = check(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else None)
    sys.exit(0 if ok else 1)
