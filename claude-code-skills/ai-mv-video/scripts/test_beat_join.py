# 2026-11-27 Rewind 인트로 반려 "강제 이어 붙인거 같아" — 이음새(디졸브 중심)가 지정 박에 오는지 확인.
from beat_join import plan

T = [0.441 + 0.5106 * i for i in range(40)]
t0, total, lens, offs = plan(T, 1, [8, 8, 8], 0.25)
assert abs(t0 - T[1]) < 1e-9 and abs(total - (T[25] - T[1])) < 1e-9
for k, o in enumerate(offs):  # 디졸브 중심 = 박
    assert abs(t0 + o + 0.125 - T[1 + 8 * (k + 1)]) < 1e-9
# xfade 로 겹친 뒤 전체 길이 = 구간 길이
assert abs(sum(lens) - 0.25 * len(offs) - total) < 1e-9
print("TEST_BEAT_JOIN_OK")
