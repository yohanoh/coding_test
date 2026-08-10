# -*- coding: utf-8
'''
링크 : https://school.programmers.co.kr/learn/courses/30/lessons/468379
'''


def _get_merge_list(col_range_list):
    '''
    row 별로 가지고 있는 col_range_list 내 col_range 를 merge 한다.
    먼저 정렬 후 겹치는 구간은 하나로 합쳐준다.
    '''
    if len(col_range_list) == 1:
        # merge 는 col_range_list 가 2 개 이상의 range 를 가질 때만 수행함
        return col_range_list

    col_range_list.sort()

    merge_list = [col_range_list[0]]

    for col_range in col_range_list[1:]:
        prev_start, prev_end = merge_list[-1]
        cur_start, cur_end = col_range

        if cur_start <= prev_end + 1:
            # 두 구간이 겹치거나 연속되는 경우
            merge_list[-1] = [prev_start, max(prev_end, cur_end)]
        else:
            merge_list.append([cur_start, cur_end])

    return merge_list


def _update_rain_drop_map(m, n, h, w, drop, rain_drop_map, prev_left_top_pos):
    '''
    지정된 drop 위치를 포함하는 선인장 구역을 구한다.
    각 row 별 col range 를 업데이트한다.
    만약 이전에 이미 탐색한 구역인 경우는 True를 리턴하고 나머지는 False 리턴
    '''
    prev_row, prev_col = prev_left_top_pos

    row_drop, col_drop = drop

    row_start = max(row_drop - h + 1, prev_row)
    row_end = min(row_drop, m - h)

    col_start = max(col_drop - w + 1, 0)
    col_end = min(col_drop, n - w)

    # rain drop 위치가 가장 마지막 left_top 이전이면 early return
    if row_end < prev_row:
        return True
    elif row_end == prev_row and col_end < prev_col:
        return True

    for row_idx in range(row_start, row_end + 1):
        rain_drop_map[row_idx].append([col_start, col_end])
        rain_drop_map[row_idx] = _get_merge_list(rain_drop_map[row_idx])

    return False


def _get_left_col_pos(col_range_list, col_start_idx, col_idx_max):
    '''
    현재 col_range_list 를 통해 가장 left 인 col pos 를 구한다.
    유효한 col pos 이 있는 경우 리턴하고 없을 경우 None 를 리턴
    '''
    col_idx = col_start_idx
    for col_range in col_range_list:
        if col_idx < col_range[0]:
            return col_idx
        else:
            col_idx = col_range[1] + 1

    if col_idx <= col_idx_max:
        return col_idx

    return None


def _get_left_top_pos(
    rain_drop_map, row_idx_max, col_idx_max, prev_left_top_pos
):
    '''
    비에 맞지 않은 가장 top left position 를 구한다.
    즉 가장 낮은 row 와 col 를 구한다.
    '''
    prev_row, prev_col = prev_left_top_pos

    for row_idx in range(prev_row, row_idx_max + 1):
        col_range_list = rain_drop_map[row_idx]
        # row_idx 에 해당하는 row 는 비맞은 구역이 없음으로 0 를 col_idx로 선정
        if not col_range_list:
            return [row_idx, 0]

        # prev_row 는 이미 prev_col 까지 확인했음으로 start 지점을 조정
        col_start_pos = prev_col if row_idx == prev_row else 0
        col_idx = _get_left_col_pos(col_range_list, col_start_pos, col_idx_max)
        if col_idx is not None:
            return [row_idx, col_idx]

    return [None, None]


def solution(m, n, h, w, drops):
    # 초기화
    left_top_pos = [0, 0]
    rain_drop_map = [[] for _ in range(m)]

    # 영역의 left top index 경계
    row_idx_max = m - h
    col_idx_max = n - w

    for drop in drops:
        # 비가 오는 영역은 별도로 체크
        is_skip = _update_rain_drop_map(
            m, n, h, w, drop, rain_drop_map, left_top_pos
        )
        if is_skip:
            continue

        # 비가 오지 않은 영역 중 left_top 를 구함
        _left_top_pos = _get_left_top_pos(
            rain_drop_map, row_idx_max, col_idx_max, left_top_pos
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
