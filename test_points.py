from points import points_for


def test_points_for_round_amounts():
    assert points_for(10_000) == 1
    assert points_for(30_000) == 3
