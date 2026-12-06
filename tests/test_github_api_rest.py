from unittest.mock import MagicMock, patch

from generator.github_api import GitHubAPI


def _resp(data):
    r = MagicMock(status_code=200)
    r.json.return_value = data
    return r


def test_rest_counts_pushevent_without_commits_list():
    api = GitHubAPI("octo")
    events = [{"type": "PushEvent", "payload": {"before": "a", "head": "b", "ref": "refs/heads/main"}}]

    def fake(method, url, **kw):
        if url.endswith("/events/public"):
            return _resp(events)
        if url.endswith("/repos"):
            return _resp([])
        if url.endswith("/search/issues"):
            return _resp({"total_count": 0})
        return _resp({"public_repos": 0})

    with patch.object(api, "_request", side_effect=fake):
        assert api._fetch_stats_rest()["commits"] >= 1
