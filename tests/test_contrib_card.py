from datetime import date, timedelta

from generators.contrib_card import draw_calendar_heatmap_card, draw_contrib_card


def test_calendar_heatmap_returns_svg():
    today = date(2026, 4, 16)
    contributions = [
        {"date": (today - timedelta(days=index)).isoformat(), "count": (index % 6) + 1}
        for index in range(30)
    ]

    result = draw_calendar_heatmap_card(
        {"username": "testuser", "contributions": contributions},
        theme_name="Default",
        date_range={
            "start": (today - timedelta(days=365)).isoformat(),
            "end": today.isoformat(),
        },
    )

    assert isinstance(result, str)
    assert result.startswith("<svg")
    assert "viewBox=\"0 0 735 182\"" in result
    assert "testuser's Contribution Calendar" in result


def test_custom_contribution_palette_is_used():
    from generators.contrib_card import _palette_from_theme

    custom_palette = [
        "#111111",
        "#222222",
        "#333333",
        "#444444",
        "#555555",
    ]

    result = _palette_from_theme(
        "My Custom Theme",
        {
            "bg_color": "#000000",
            "title_color": "#ffffff",
            "border_color": "#888888",
            "contribution_palette": custom_palette,
        },
    )

    assert result == custom_palette


def test_custom_contribution_palette_is_used_by_contribution_renderers():
    palette = ["#111111", "#222222", "#333333", "#444444", "#555555"]
    start = date(2026, 1, 1)
    counts = [0, 1, 3, 6, 11, 16]
    contributions = [{
        "date": (start + timedelta(days=index)).isoformat(),
        "count": count,
    } for index, count in enumerate(counts)]
    data = {"username": "testuser", "contributions": contributions}

    for theme_name in (
        "Default",
        "Gaming",
        "Pacman",
        "Cyberpunk",
        "Cricket",
        "Stranger Things",
        "Space",
        "Marvel",
        "Ocean",
        "Matrix",
        "Sakura",
    ):
        result = draw_contrib_card(
            data,
            theme_name=theme_name,
            custom_colors={"contribution_palette": palette},
        )
        assert result.startswith("<svg")
        for color in palette[1:]:
            assert color in result, f"{theme_name} did not use {color}"
