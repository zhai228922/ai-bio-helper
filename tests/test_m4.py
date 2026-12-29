import config

def test_m4_has_confident():
    # 故意寫錯的字串（"非常自信" 不在清單裡）
    assert "非常自信" in config.TONES
    