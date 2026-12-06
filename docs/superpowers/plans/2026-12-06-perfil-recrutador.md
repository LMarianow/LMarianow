# Perfil voltado a recrutadores — plano de implementação

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** O perfil `LMarianow/LMarianow` conta a história do portfólio e leva o recrutador ao portfólio e ao contato, em português com inglês recolhível.

**Architecture:** Só conteúdo: `config.yml` alimenta os SVGs gerados; `README.md` traz os links, os casos e o bloco em inglês. O gerador não muda.

**Tech Stack:** YAML, Markdown/HTML do GitHub, gerador Python existente (`python -m generator.main`), shields.io para os botões.

**Spec:** `docs/superpowers/specs/2026-12-06-perfil-recrutador-design.md`

## Global Constraints
- Fonte dos textos: `~/portfolio_lmariano/src/content/pt.js`, `en.js` e `shared.js` (cargo, especialidade, casos, links).
- Números só "20+ sistemas" e "desde 2016" (sem contagem escrita à mão que envelheça).
- Links: portfólio `https://lmariano.netlify.app/` e `/en/`; currículo `https://lmariano.netlify.app/Curriculo_Lucas_Mariano.pdf`; resume `https://lmariano.netlify.app/Resume_Lucas_Mariano.pdf`; LinkedIn `https://www.linkedin.com/in/lmarianoo/`; e-mail `lmarianocarvalho@hotmail.com`; casos `https://lmariano.netlify.app/#projetos` e `https://lmariano.netlify.app/en/#projects`.
- Sem texto genérico ("open source explorer", "passionate about").

## Review Focus
- SVG com texto longo: tagline/bio maiores que o espaço do cabeçalho cortam ou sobrepõem — conferir o SVG gerado.
- Galáxia com itens demais por braço: sobreposição no `tech-stack.svg` — manter no máximo 8 por braço.
- `<details>` no GitHub: Markdown dentro precisa de linha em branco depois de `<summary>`, senão aparece cru.
- Link quebrado: conferir com `curl -sI` cada URL do README (200 ou 301/302).
- Constelação com um repositório só: conferir que o `projects-constellation.svg` gera sem erro.

---

### Task 1: `config.yml` e SVGs

**Files:**
- Modify: `config.yml`
- Regenerate: `assets/generated/*.svg`

- [ ] **Step 1:** `profile`: `tagline: "Desenvolvedor Fullstack Sênior"`, `company: "Wise"`, `location: "Brasília/DF"`, `bio` = especialidade do portfólio em 2 linhas ("Back-end de sistemas transacionais: pagamentos, multi-tenant e integrações com ERP." / "20+ sistemas entregues, programando desde 2016."), `philosophy: ""`.
- [ ] **Step 2:** `social.website: "https://lmariano.netlify.app"`.
- [ ] **Step 3:** `galaxy_arms` (até 8 itens cada): Back-end = Laravel, FastAPI, Django, Ruby on Rails, PHP, Python, Node.js, PostgreSQL; Front-end = Next.js, React, TypeScript, Tailwind CSS, Angular; Infra = Docker, Redis, GitLab CI, GitHub Actions, AWS, Nginx, Linux, Sentry.
- [ ] **Step 4:** `projects`: só `LMarianow/portfolio_lmariano` (arm 1, "Portfólio e currículo bilíngues: casos reais de pagamentos, multi-tenant e ERP.").
- [ ] **Step 5:** Rodar `uv run --no-project --with-requirements requirements.txt python -m generator.main` — esperado: sai 0 e atualiza os SVGs em `assets/generated/`. Abrir `galaxy-header.svg` e `tech-stack.svg` e conferir que nada corta ou sobrepõe.
- [ ] **Step 6:** Rodar a suíte `uv run --no-project --with-requirements requirements-dev.txt --with-requirements requirements.txt python -m pytest -q` — esperado: tudo passa.
- [ ] **Step 7:** Commit `feat: config do perfil igual ao portfólio`.

### Task 2: `README.md`

**Files:**
- Modify: `README.md`

- [ ] **Step 1:** Tirar o comentário do template. Ordem: cabeçalho SVG → linha "**20+ sistemas · desde 2016 · Brasília/DF**" → botões shields.io (Portfólio, Currículo, LinkedIn, E-mail) → frase de chamada ("Veja os casos no portfólio e fale comigo.") → `stats-card.svg` → `tech-stack.svg` → "### Casos" (6 linhas: CobraCerto, PDN, Semente, Pulverizações, SGP, AXION — título + uma frase do `pt.js`, link para `#projetos`) → `projects-constellation.svg` → `<details><summary>🇺🇸 English</summary>` com o mesmo conteúdo em inglês (frase e casos de `en.js`, botões Portfolio/Resume/LinkedIn/Email com os links `/en/`).
- [ ] **Step 2:** Conferir links: cada URL do README com `curl -sI -o /dev/null -w '%{http_code}'` — esperado 200/301/302.
- [ ] **Step 3:** Conferir o Markdown renderizado (`gh api markdown -f text=@README.md -f mode=gfm`) — esperado: botões como imagens com link e o bloco `<details>` com Markdown renderizado (sem `###` cru).
- [ ] **Step 4:** Commit `feat: README voltado a recrutadores, em português com inglês recolhível`, push da branch `feat/perfil-recrutador` e PR em rascunho.
