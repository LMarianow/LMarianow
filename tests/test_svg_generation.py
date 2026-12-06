"""Tests for SVG generation (SVGBuilder + templates)."""

import pytest

from generator.config import validate_config
from generator.svg_builder import SVGBuilder
from generator.templates import stats_card


class TestSVGBuilder:
    def test_init(self, svg_builder):
        assert svg_builder.config["username"] == "galaxy-dev"

    def test_render_galaxy_header_valid_svg(self, svg_builder):
        svg = svg_builder.render_galaxy_header()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    def test_galaxy_header_contains_name(self, svg_builder):
        svg = svg_builder.render_galaxy_header()
        assert "Nyx Orion" in svg

    def test_galaxy_header_contains_animations(self, svg_builder):
        svg = svg_builder.render_galaxy_header()
        assert "animate" in svg

    def test_render_stats_card_valid_svg(self, svg_builder):
        svg = svg_builder.render_stats_card()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    def test_stats_card_contains_formatted_values(self, svg_builder):
        svg = svg_builder.render_stats_card()
        assert "1.8k" in svg  # commits=1847
        assert "342" in svg   # stars
        assert "156" in svg   # prs

    def test_render_tech_stack_valid_svg(self, svg_builder):
        svg = svg_builder.render_tech_stack()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    def test_tech_stack_contains_language_names(self, svg_builder):
        svg = svg_builder.render_tech_stack()
        assert "Python" in svg
        assert "TypeScript" in svg

    def test_render_projects_constellation_valid_svg(self, svg_builder):
        svg = svg_builder.render_projects_constellation()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    def test_projects_constellation_contains_repo_names(self, svg_builder):
        svg = svg_builder.render_projects_constellation()
        assert "nebula-ui" in svg
        assert "stargate-api" in svg


class TestEdgeCases:
    def test_empty_projects(self, cfg, sample_stats, sample_languages):
        cfg["projects"] = []
        config = validate_config(cfg)
        builder = SVGBuilder(config, sample_stats, sample_languages)
        svg = builder.render_projects_constellation()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    def test_empty_languages(self, cfg, sample_stats):
        config = validate_config(cfg)
        builder = SVGBuilder(config, sample_stats, {})
        svg = builder.render_tech_stack()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    def test_zero_stats(self, cfg, sample_languages):
        config = validate_config(cfg)
        zero_stats = {"commits": 0, "stars": 0, "prs": 0, "issues": 0, "repos": 0}
        builder = SVGBuilder(config, zero_stats, sample_languages)
        svg = builder.render_stats_card()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    def test_stats_card_empty_metrics(self, cfg):
        svg = stats_card.render({}, [], cfg["theme"])
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")


def _constelacao(qtd):
    from generator.templates import projects_constellation

    arms = [{"name": n, "color": c, "items": []} for n, c in
            (("Front-end", "dendrite_violet"), ("Back-end", "synapse_cyan"), ("Infra", "axon_amber"))]
    theme = {k: "#123456" for k in ("void", "nebula", "star_dust", "synapse_cyan", "dendrite_violet",
                                    "axon_amber", "text_bright", "text_dim", "text_faint")}
    projs = [{"repo": f"x/Caso{i}", "arm": i % 3, "description": "Descrição curta"} for i in range(qtd)]
    return projects_constellation.render(projs, arms, theme)


def test_constellation_six_projects_in_two_rows():
    svg = _constelacao(6)
    assert 'height="380"' in svg  # 220 + uma linha de 160
    for i in range(6):
        assert f">Caso{i}<" in svg
    assert svg.count('transform="translate(0, 160)"') == 4  # 3 cartões + as linhas de conexão da 2ª linha


def test_constellation_three_projects_keeps_one_row():
    svg = _constelacao(3)
    assert 'height="220"' in svg and 'translate(0, 160)' not in svg


def test_constellation_caps_at_six():
    assert ">Caso6<" not in _constelacao(8)
