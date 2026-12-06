from types import SimpleNamespace
from unittest.mock import patch

import pytest
import requests

from generator import main


def test_falha_de_conexao_em_fetch_stats_aborta_sem_gerar_svgs():
    with patch.object(main.GitHubAPI, "fetch_stats", side_effect=requests.ConnectionError("offline")), \
         patch.object(main.GitHubAPI, "fetch_languages", return_value={}), \
         patch.object(main, "SVGBuilder", side_effect=AssertionError("SVGs gerados com stats zerados")):
        with pytest.raises(SystemExit) as exc:
            main.generate(SimpleNamespace(demo=False))
    assert exc.value.code != 0
