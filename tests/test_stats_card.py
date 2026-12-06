

def test_icon_sits_above_number_without_overlap():
    import re

    from generator.templates import stats_card

    svg = stats_card.render({"prs": 9}, ["prs"], {k: "#000000" for k in (
        "void", "nebula", "star_dust", "synapse_cyan", "dendrite_violet", "axon_amber",
        "text_bright", "text_dim", "text_faint")})
    icon_top = float(re.search(r'translate\(-8, (-?[\d.]+)\)', svg).group(1))
    num = re.search(r'<text x="0" y="(-?[\d.]+)"[^>]*font-size="(\d+)"', svg)
    number_top = float(num.group(1)) - 0.75 * float(num.group(2))  # altura das maiúsculas ~0,75 da fonte
    assert icon_top + 16 + 4 <= number_top  # ícone de 16 px e folga de 4 px
