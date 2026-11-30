"""회귀: 영수증 번호를 그림이 덮으면 check_card 가 FAIL 해야 한다.
사고 배경(2026-11-25): 번호를 그림 윗줄에 넣었는데 저장 앵커가 두 줄 위라 그림에 가려짐 → "번호 없잖아 뭘한겨".
"""
import os, sys, tempfile
import openpyxl
from openpyxl.drawing.image import Image
from openpyxl.styles import Font
from PIL import Image as PImg
sys.path.insert(0, os.path.dirname(__file__))
from check_card import check


def make(tmp, img_row):
    png = os.path.join(tmp, 'r.png'); PImg.new('RGB', (40, 80), 'white').save(png)
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = '01'; rs = wb.create_sheet('영수증')
    ws['A4'] = 5; ws['B4'] = '맥앤윕'; ws['G4'] = '5531-8440-0984-4034'; ws['H4'] = 24000; ws['Q4'] = '박성환'
    rs['A10'] = 5; rs['A10'].font = Font(color='FFFF0000', bold=True)
    im = Image(png); rs.add_image(im, f'A{img_row}')
    p = os.path.join(tmp, f't{img_row}.xlsx'); wb.save(p); return p


def test():
    with tempfile.TemporaryDirectory() as tmp:
        assert check(make(tmp, 11), 24000) is True      # 그림이 번호 아래
        assert check(make(tmp, 9), 24000) is False      # 그림이 번호를 덮음
        assert check(make(tmp, 11), 99999) is False     # 합계 불일치
    print('TEST_OK')


if __name__ == '__main__':
    test()
