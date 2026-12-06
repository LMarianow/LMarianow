from unittest.mock import MagicMock, Mock, patch

import pytest

from generator.github_api import GitHubAPI


def test_graphql_commits_ignore_restricted_contributions():
    resp = MagicMock()
    resp.json.return_value = {
        "data": {
            "user": {
                "contributionsCollection": {
                    "totalCommitContributions": 2,
                    "restrictedContributionsCount": 3,
                },
                "repositories": {"totalCount": 1, "nodes": [{"stargazerCount": 0}],
                                 "pageInfo": {"hasNextPage": False, "endCursor": None}},
                "pullRequests": {"totalCount": 0},
                "issues": {"totalCount": 0},
            }
        }
    }
    with patch.object(GitHubAPI, "_request", return_value=resp):
        stats = GitHubAPI("octo", token="t").fetch_stats()
    assert stats["commits"] == 2
    assert stats["contributions"] == 5  # públicas + privadas (restricted)
@pytest.mark.parametrize(("first_repo_stars", "expected_stars"), [(0, 7), (3, 10)])
def test_stars_include_repositories_after_first_page(monkeypatch, first_repo_stars, expected_stars):
    api = GitHubAPI("galaxy-dev", token="test-token")

    def page(stars, end_cursor, has_next):
        response = Mock()
        response.json.return_value = {"data": {"user": {
            "repositoriesContributedTo": {"totalCount": 0},
            "pullRequests": {"totalCount": 2},
            "issues": {"totalCount": 1},
            "contributionsCollection": {
                "totalCommitContributions": 4, "restrictedContributionsCount": 1,
            },
            "repositories": {
                "totalCount": 101,
                "nodes": [{"stargazerCount": count} for count in stars],
                "pageInfo": {"endCursor": end_cursor, "hasNextPage": has_next},
            },
        }}}
        return response

    request = Mock(side_effect=[
        page([first_repo_stars] + [0] * 99, "repo-100", True),
        page([7], "repo-101", False),
    ])
    monkeypatch.setattr(api, "_request", request)

    stats = api.fetch_stats()

    assert stats["stars"] == expected_stars
    assert request.call_count == 2
    assert request.call_args.kwargs["json"]["variables"]["cursor"] == "repo-100"


def test_contributions_metric_has_label_icon_and_color():
    from generator.utils import METRIC_COLORS, METRIC_ICONS, METRIC_LABELS

    assert METRIC_LABELS["contributions"] == "Contributions"
    assert "contributions" in METRIC_ICONS and "contributions" in METRIC_COLORS
