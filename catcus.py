# -*- coding: utf-8
'''
링크 : https://school.programmers.co.kr/learn/courses/30/lessons/468379
'''

import collections


def _get_row_min(m, n, w, rain_drop_time):
    # 영역의 left top index 임으로 0 ~ n - w 로 제한됨
    col_max_cnt = n - w + 1
    row_min = [[0] * col_max_cnt for _ in range(m)]

    for row_idx in range(m):
        rain_drop_time_cols = rain_drop_time[row_idx]

        # col_idx 를 저장하는 deque
        dq = collections.deque()

        for col_idx in range(n):
            # 최솟값을 찾아야함으로 같거나 큰 값은 deque 에서 제거
            while (
                dq and (
                    rain_drop_time_cols[dq[-1]] >
                    rain_drop_time_cols[col_idx]
                )
            ):
                dq.pop()

            dq.append(col_idx)

            # w 범위를 벗어나는 경우는 pop
            while dq and dq[0] < col_idx - w + 1:
                dq.popleft()

            # w 범위를 탐색했음으로 최솟값 정보를 업데이트
            if col_idx >= w - 1:
                row_min[row_idx][col_idx - w + 1] = dq[0]

    return row_min


def _get_left_top_pos(m, n, h, w, rain_drop_time, row_min):
    left_top_pos = (0, 0)
    max_value = 1

    # 영역의 left top index 임으로 0 ~ n - w 로 제한됨
    col_max_cnt = n - w + 1
    for col_idx in range(col_max_cnt):
        dq = collections.deque()

        for row_idx in range(m):
            # 마찬가지로 최솟값을 찾아야함으로 같거나 큰 값은 deque 에서 제거
            while dq:
                dq_row = dq[-1]
                dq_col = row_min[dq_row][col_idx]
                dq_value = rain_drop_time[dq_row][dq_col]

                current_col = row_min[row_idx][col_idx]
                current_value = rain_drop_time[row_idx][current_col]

                if dq_value > current_value:
                    dq.pop()
                else:
                    break

            dq.append(row_idx)

            # w x h 내에서 구한 최솟값과 이전 최소값을 비교하여 갱신
            if dq and dq[0] < row_idx - h + 1:
                dq.popleft()

            if row_idx >= h - 1:
                min_row_idx = dq[0]
                min_col_idx = row_min[min_row_idx][col_idx]
                _value = rain_drop_time[min_row_idx][min_col_idx]
                _left_top_pos = (row_idx - h + 1, col_idx)

                if (
                    _value > max_value or
                    (
                        _value == max_value and
                        _left_top_pos < left_top_pos
                    )
                ):
                    max_value = _value
                    left_top_pos = _left_top_pos

    return list(left_top_pos)


def solution(m, n, h, w, drops):
    limit = len(drops) + 1
    rain_drop_time = [[limit] * n for _ in range(m)]

    # 시간에 따른 drop 위치에 따라 시간 정보를 업데이트
    # time 이 클 수록 해당 좌표는 나중에 비가 내림 (혹은 안 내림)
    for time, drop in enumerate(drops):
        row_drop, col_drop = drop
        rain_drop_time[row_drop][col_drop] = time + 1

    # row 별로 w 범위 내에서 최솟값을 찾는다.
    row_min = _get_row_min(m, n, w, rain_drop_time)

    # col 를 돌면서 h 범위 내 최솟값을 찾는다.
    # 이전 단계에서 w 범위 내 row 의 최솟값을 찾았음으로 w x h 내 최솟값을 찾는
    # 것과 같다.
    # 구해진 최솟값은 해당 선인장 구역이 비를 최초로 맞는 시각이다.
    # 즉 해당 시각이 가장 큰 (가장 늦은) left top 좌표를 구하면 된다.
    return _get_left_top_pos(m, n, h, w, rain_drop_time, row_min)


if __name__ == "__main__":
    print("===================================================")
    m = 4
    n = 5
    h = 2
    w = 2
    drops = [[0, 0], [3, 1], [1, 3], [2, 4], [1, 1], [2, 2], [2, 3], [0, 4]]
    print(f"m : {m}, n : {n}, h : {h}, w : {w}")
    print(f"drops : {drops}")
    ok = [2, 2]
    ret = solution(m, n, h, w, drops)
    print(f"ok : {ok}, ret : {ret}")
    assert ok == ret
    print("===================================================")
    m = 3
    n = 3
    h = 1
    w = 1
    drops = [[0, 0], [0, 1], [0, 2], [1, 0]]
    print(f"m : {m}, n : {n}, h : {h}, w : {w}")
    print(f"drops : {drops}")
    ok = [1, 1]
    ret = solution(m, n, h, w, drops)
    print(f"ok : {ok}, ret : {ret}")
    assert ok == ret

    print("===================================================")
    m = 4
    n = 6
    h = 3
    w = 4
    drops = [[1, 2]]
    print(f"m : {m}, n : {n}, h : {h}, w : {w}")
    print(f"drops : {drops}")
    ok = [0, 0]
    ret = solution(m, n, h, w, drops)
    print(f"ok : {ok}, ret : {ret}")
    assert ok == ret

    print("===================================================")
    m = 4
    n = 6
    h = 1
    w = 2
    drops = [
        [0, 1], [0, 3], [0, 5], [1, 1], [1, 3], [1, 5], [2, 1], [2, 3], [2, 5],
        [3, 1], [3, 3], [3, 5]
    ]
    print(f"m : {m}, n : {n}, h : {h}, w : {w}")
    print(f"drops : {drops}")
    ok = [3, 4]
    ret = solution(m, n, h, w, drops)
    print(f"ok : {ok}, ret : {ret}")
    assert ok == ret

    print("===================================================")
    m = 2
    n = 2
    h = 2
    w = 2
    drops = [[0, 0], [0, 1], [1, 1], [1, 0]]
    print(f"m : {m}, n : {n}, h : {h}, w : {w}")
    print(f"drops : {drops}")
    ok = [0, 0]
    ret = solution(m, n, h, w, drops)
    print(f"ok : {ok}, ret : {ret}")
    assert ok == ret

    print("===================================================")
    m = 4
    n = 4
    h = 3
    w = 1
    drops = [[2, 0], [1, 3], [3, 2], [0, 1]]
    print(f"m : {m}, n : {n}, h : {h}, w : {w}")
    print(f"drops : {drops}")
    ok = [0, 2]
    ret = solution(m, n, h, w, drops)
    print(f"ok : {ok}, ret : {ret}")
    assert ok == ret

    print("===================================================")
    # 경계값: m, n, h, w 모두 최소값(1)인 경우
    # 유일한 후보 위치 [0, 0] 이 비를 맞아도 대안이 없어 그대로 유지되어야 함
    m = 1
    n = 1
    h = 1
    w = 1
    drops = [[0, 0]]
    print(f"m : {m}, n : {n}, h : {h}, w : {w}")
    print(f"drops : {drops}")
    ok = [0, 0]
    ret = solution(m, n, h, w, drops)
    print(f"ok : {ok}, ret : {ret}")
    assert ok == ret

    print("===================================================")
    # 경계값: 극단적으로 얇고 긴 그리드 (n = 1, m*n 제약 하에서의 종횡비 극단)
    # w = 1 로 고정되어 col 방향 슬라이딩 윈도우가 사실상 무의미해지고
    # h 방향 슬라이딩 윈도우 로직만으로 정확한 window 시작 위치를 계산해야 함
    m = 6
    n = 1
    h = 3
    w = 1
    drops = [[2, 0], [5, 0], [0, 0], [4, 0]]
    print(f"m : {m}, n : {n}, h : {h}, w : {w}")
    print(f"drops : {drops}")
    ok = [3, 0]
    ret = solution(m, n, h, w, drops)
    print(f"ok : {ok}, ret : {ret}")
    assert ok == ret

    print("===================================================")
    # 경계값: h = m (윈도우가 세로 전체를 덮음)
    # 유효한 row 방향 윈도우가 단 하나(row_idx = 0)뿐인 상황에서도
    # 그 윈도우의 시작 위치가 정확히 계산되는지 확인
    m = 3
    n = 5
    h = 3
    w = 2
    drops = [[0, 0], [1, 4], [2, 2], [0, 3]]
    print(f"m : {m}, n : {n}, h : {h}, w : {w}")
    print(f"drops : {drops}")
    ok = [0, 1]
    ret = solution(m, n, h, w, drops)
    print(f"ok : {ok}, ret : {ret}")
    assert ok == ret

    print("===================================================")
    # 경계값: drops 길이 = m * n (그리드의 모든 칸에 비가 옴, h = w = 1)
    # 모든 칸의 rain_drop_time 이 채워진 뒤에도 그 중 최댓값(가장 늦게
    # 비를 맞는 위치)이 정확히 계산되는지 확인
    m = 3
    n = 3
    h = 1
    w = 1
    drops = [[r, c] for r in range(m) for c in reversed(range(n))]
    print(f"m : {m}, n : {n}, h : {h}, w : {w}")
    print(f"drops : {drops}")
    ok = [2, 0]
    ret = solution(m, n, h, w, drops)
    print(f"ok : {ok}, ret : {ret}")
    assert ok == ret

    print("===================================================")
    # 경계값: 인접한 두 drop 이 만드는 안전 구간의 경계 확인
    # (이전 range-merge 기반 구현에서 유래한 케이스로, 두 구현 간
    # 결과 일관성을 검증하기 위해 유지)
    m = 1
    n = 6
    h = 1
    w = 2
    drops = [[0, 1], [0, 3]]
    print(f"m : {m}, n : {n}, h : {h}, w : {w}")
    print(f"drops : {drops}")
    ok = [0, 4]
    ret = solution(m, n, h, w, drops)
    print(f"ok : {ok}, ret : {ret}")
    assert ok == ret

    print("===================================================")
    # 성능: 짝수 col 만 열 우선(column-major) 순서로 비가 내리는
    # 조밀한 다중 drops 패턴에서도 O(m*n) 슬라이딩 윈도우 로직이
    # 정상 동작하는지 확인
    m = 20
    n = 20
    h = 1
    w = 1
    drops = [[r, c] for c in range(0, n, 2) for r in range(m)]
    print(f"m : {m}, n : {n}, h : {h}, w : {w}")
    print(f"len(drops) : {len(drops)} (col-major, even columns only)")
    ok = [0, 1]
    ret = solution(m, n, h, w, drops)
    print(f"ok : {ok}, ret : {ret}")
    assert ok == ret
