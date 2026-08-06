# -*- coding: utf-8
'''
링크 : https://school.programmers.co.kr/learn/courses/30/lessons/468379
'''


def _mark_rain_drop_pos(m, n, h, w, drop, desert_map, prev_left_top_pos,
                        zero_mask):
    prev_row, prev_col = prev_left_top_pos

    '''
    지정된 drop 위치를 포함하는 선인장 구역를 구한다.
    구역은 left top 의 포인트 위치로 한다.
    '''
    row_drop, col_drop = drop

    row_start = max(row_drop - h + 1, prev_row)
    row_end = min(row_drop, m - h)

    col_start = max(col_drop - w + 1, 0)
    col_end = min(col_drop, n - w)

    '''
    rain drop 위치가 가장 마지막 left_top 이전이면 early return
    '''
    if row_end < prev_row:
        return
    elif row_end == prev_row and col_end < prev_col:
        return

    for row in range(row_start, row_end + 1):
        desert_map[row][
            col_start:col_end + 1
        ] = zero_mask[:col_end - col_start + 1]


def _get_left_top_pos(
    desert_map, row_idx_max, col_idx_max, prev_left_top_pos
):
    prev_row, prev_col = prev_left_top_pos

    '''
    이전 left top 이 아직 유지된다면, early return
    '''
    if desert_map[prev_row][prev_col] == 1:
        return prev_left_top_pos

    '''
    이전 left top 보다 이전 position 은 탐색이 불필요함으로 범위 조정
    '''
    row = desert_map[prev_row]
    for col_idx in range(prev_col, col_idx_max + 1):
        if row[col_idx] == 1:
            return [prev_row, col_idx]

    for row_idx in range(prev_row + 1, row_idx_max + 1):
        row = desert_map[row_idx]

        try:
            col_idx = row.index(1, 0, col_idx_max + 1)
            return [row_idx, col_idx]
        except ValueError:
            pass

    return [None, None]


def solution(m, n, h, w, drops):
    '''
    좌표는 row, col 순으로
    '''
    left_top_pos = [0, 0]

    # 초기화
    desert_map = [[1] * n for _ in range(m)]
    zero_mask = [0] * n

    # 영역의 left top index 경계
    row_idx_max = m - h
    col_idx_max = n - w

    for drop in drops:
        # 비가 오는 영역은 별도로 체크
        _mark_rain_drop_pos(
            m, n, h, w, drop, desert_map, left_top_pos, zero_mask
        )
        # 비가 오지 않은 영역 중 left_top 를 구함
        # 단, 모두 비에 맞은 경우는 에러를 raise 함
        _left_top_pos = _get_left_top_pos(
            desert_map, row_idx_max, col_idx_max, left_top_pos
        )
        if _left_top_pos == [None, None]:
            break
        else:
            left_top_pos = _left_top_pos

    return left_top_pos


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
