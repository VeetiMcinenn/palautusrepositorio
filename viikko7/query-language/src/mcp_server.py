from pathlib import Path

from mcp.server import MCPServer

from matchers import All, And, HasAtLeast, HasFewerThan, PlaysIn
from player_reader import PlayerReader
from statistics import Statistics

URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
LOG_FILE = Path(__file__).parent.parent / "mcp.log"

stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")


def log(message: str):
    # palvelin ei saa tulostaa stdoutiin, joten loki kirjoitetaan tiedostoon
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        print(message, file=f)


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points (goals + assists) in the NHL 2024-25 season.

    Each row has the format: name, team, goals + assists = points.
    """
    log(f"top_scorers(how_many={how_many!r})")
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return all players of one NHL team in the 2024-25 season, sorted by points (best first).

    `team` is the three-letter team abbreviation in upper case, e.g. "NYR" (New York Rangers),
    "EDM" (Edmonton Oilers), "PHI" (Philadelphia Flyers), "BOS", "TOR", "PIT".
    """
    log(f"team_players(team={team!r})")
    players = sorted(stats.team(team.upper()), key=lambda p: p.points, reverse=True)
    return [str(player) for player in players]


@mcp.tool()
def query_players(
    team: str | None = None,
    min_goals: int = 0,
    max_goals: int | None = None,
    min_assists: int = 0,
    max_assists: int | None = None,
) -> str:
    """Query NHL 2024-25 players with conditions that are combined with AND.

    Query syntax (all parameters optional):
    - team: three-letter team abbreviation, e.g. "NYR"; omit to search all teams
    - min_goals / min_assists: player has AT LEAST this many (inclusive, >=)
    - max_goals / max_assists: player has FEWER THAN this many (exclusive, <)

    Example: "NYR players with at least 10 but under 20 goals"
    -> team="NYR", min_goals=10, max_goals=20.

    Returns one player per line (name, team, goals + assists = points), best first,
    or a message if no player matches.
    """
    log(
        f"query_players(team={team!r}, min_goals={min_goals!r}, max_goals={max_goals!r}, "
        f"min_assists={min_assists!r}, max_assists={max_assists!r})"
    )
    conditions = [
        HasAtLeast(min_goals, "goals"),
        HasAtLeast(min_assists, "assists"),
    ]
    if team:
        conditions.append(PlaysIn(team.upper()))
    if max_goals is not None:
        conditions.append(HasFewerThan(max_goals, "goals"))
    if max_assists is not None:
        conditions.append(HasFewerThan(max_assists, "assists"))

    matcher = And(All(), *conditions)
    players = sorted(stats.matches(matcher), key=lambda p: p.points, reverse=True)

    if not players:
        return "Ei hakuehtoja vastaavia pelaajia."

    return "\n".join(str(player) for player in players)


if __name__ == "__main__":
    mcp.run()
