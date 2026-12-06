# Perfil do GitHub voltado a recrutadores — design curto

## Intenção
O perfil `LMarianow/LMarianow` serve a recrutadores. Em poucos segundos eles precisam ver um dev fullstack sênior com experiência real, ir para o portfólio (lmariano.netlify.app) e entrar em contato. Hoje o perfil ainda tem o texto do template, um link de site antigo e projetos de exemplo.

## Objetivos
- Mesma história do portfólio: Desenvolvedor Fullstack Sênior, 20+ sistemas, programando desde 2016, especialidade em back-end de sistemas transacionais (pagamentos, multi-tenant, integrações com ERP).
- Chamada para ação no topo: Portfólio, Currículo (PDF), LinkedIn e e-mail.
- Português primeiro; inglês em `<details>` recolhível, com os mesmos links (portfólio /en/, Resume PDF).
- Casos do portfólio (CobraCerto, PDN, Semente, Pulverizações, SGP, AXION…) em lista curta, uma linha cada, com link para a seção de projetos do portfólio.

## Fora do escopo
- Mudar o gerador de SVG (abordagens B e C descartadas).
- Mostrar código dos projetos de clientes (são privados).

## Anti-objetivos
- Texto genérico ("open source explorer", "passionate about…").
- Número escrito à mão que fique desatualizado: usar "20+" e "desde 2016", como o portfólio.

## Abordagens
- **A (escolhida): `config.yml` + README.** Os SVGs saem certos a partir do config (em português); o texto bilíngue, os links e os casos ficam no README. Sem mudar código.
- B: SVG novo de casos no gerador. Descartada: mais código e testes, e a imagem só aceita um link.
- C: SVGs nas duas línguas. Descartada: o dobro de imagens, sem ganho de cliques.

## O que muda
- `config.yml`: `tagline` "Desenvolvedor Fullstack Sênior"; `company` "Wise"; `bio` com a especialidade do portfólio; `philosophy` removida ou curta; `social.website` https://lmariano.netlify.app; braços da galáxia com a stack real (Laravel, FastAPI, Django, Rails, Next.js, React, PostgreSQL, Redis, Docker, GitLab CI…); `projects` só com repositórios públicos de verdade (`LMarianow/portfolio_lmariano`).
- `README.md`: sem o comentário do template; cabeçalho SVG; linha "20+ sistemas · desde 2016 · Brasília/DF"; botões (badges shields.io) de Portfólio, Currículo, LinkedIn e E-mail; telemetria; stack; "Casos" em lista com link para `https://lmariano.netlify.app/#projetos`; bloco `<details><summary>English</summary>` com o mesmo conteúdo em inglês e links `/en/` e `Resume_Lucas_Mariano.pdf`.
- Regenerar os SVGs (`python -m generator.main`) e conferir que a suíte de testes passa.

## Decisões minhas (o usuário pode corrigir)
- Links dos casos vão para a seção de projetos (o portfólio não tem âncora por projeto).
- Textos dos casos resumidos do `src/content/pt.js` e `en.js` do portfólio.
- Entrega como PR em rascunho no `LMarianow/LMarianow`.
