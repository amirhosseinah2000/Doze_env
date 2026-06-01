def leaderboard_items(results):
    return sorted(
        results.items(),
        key=lambda item: (
            -score(item[1]),
            -item[1]["wins"],
            item[1]["losses"],
            -item[1]["draws"],
            item[0].lower(),
        ),
    )


def score(stats):
    return stats["wins"] * 3 + stats["draws"] - stats["losses"]
