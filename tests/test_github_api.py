from unittest.mock import MagicMock, patch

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
                "repositories": {"totalCount": 1, "nodes": [{"stargazerCount": 0}]},
                "pullRequests": {"totalCount": 0},
                "issues": {"totalCount": 0},
            }
        }
    }
    with patch.object(GitHubAPI, "_request", return_value=resp):
        stats = GitHubAPI("octo", token="t").fetch_stats()
    assert stats["commits"] == 2
