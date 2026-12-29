import config

def test_m1_tones_count():
    # 故意寫錯的預期值（目前有 6 種語氣，故意斷言 99）
    assert len(config.TONES) == 99