from unittest.mock import Mock

import pytest

from generator.github_api import GitHubAPI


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
