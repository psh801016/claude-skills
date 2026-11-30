# 회귀: start_match_check.corr — 같은 그림은 높고, 다른 그림은 낮아야 한다(시작 사진 무시 컷 잡기).
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from start_match_check import corr

rng = np.random.default_rng(0)
a = rng.random((90, 160)).astype(np.float32)
assert corr(a, a + rng.normal(0, 0.05, a.shape).astype(np.float32)) > 0.9
assert corr(a, rng.random((90, 160)).astype(np.float32)) < 0.2
print("TEST_OK")
