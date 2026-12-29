import config


def test_tones_has_all():
    for tone in ["正式", "親切", "簡潔", "熱情", "謙虛", "自信"]:
        assert tone in config.TONES