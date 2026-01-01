from main import calc

def test_main():
    assert calc(11, ["R8"])[0] == 19
    assert calc(19, ["L19"])[0] == 0
    assert calc(0, ["L1"])[0] == 99
    assert calc(99, ["R1"])[0] == 0
    assert calc(5, ["L10"])[0] == 95
    assert calc(95, ["R5"])[0] == 0
    assert calc(5, ["L10", "R5"])[0] == 0


if __name__ == "__main__":
    test_main()