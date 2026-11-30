# 회귀: lead_center_check.verdict — 리더 이동(220행)·어두워짐(219행) 반려를 잡는지.
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lead_center_check import verdict

assert verdict([0.5, 0.51, 0.49], [100, 98, 99]) == "LEAD_CENTER_OK"
assert "가운데" in verdict([0.5, 0.62, 0.5], [100, 100, 100])      # 하이 1부: 리더가 옆으로 감
assert "밝기" in verdict([0.5, 0.5, 0.5], [180, 120, 118])           # 흰 격납고 → 회색
assert "안 보임" in verdict([None, None, 0.5], [100, 100, 100])
print("TEST_OK")
