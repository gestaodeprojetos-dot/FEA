# FEA · Aprendizados com o André (páginas)

Registro diário do que o André faz a mais, muda ou corrige nas páginas do lp-joaopithon. Cada item vira regra para a próxima entrega.

## 18/12/2026

1. **Trava do build (comparação com a main):** antes de publicar, o André compara o `dist/` da branch com o build da `main`. Só podem mudar as páginas do pedido e o CSS/JS delas. Se um arquivo comum (ex.: `elite-diagnostico.js`, usado por 3 páginas) muda, o HTML de outras páginas muda junto e a PR NÃO é publicada. Regra: evitar mexer em módulo comum; se for inevitável, dizer na PR quais páginas mudam e por quê, com o diff do build (`build-diff.txt`).
2. **Registro no CLAUDE.md do repo:** toda página nova ou alterada ganha uma entrada no CLAUDE.md do lp-joaopithon com rotas, arquivos, decisões, testes (onde estão as saídas em `referencias/<projeto>/testes/`) e, depois de publicada, "no ar às HHhMMminSSs de dd/mm, commit xxxxx". Minhas PRs devem sair com essa entrada já escrita (sem o horário no ar, que entra após a publicação).
3. **Clones para teste A/B:** clone de página (ex.: `/cpx/upsell-c/`, `-d/`, `-e/` iguais à B) reaproveita o mesmo CSS, sem cópia, e muda só o comentário do topo e o que vem do endereço (canonical, `og:url`). Na documentação: "Mudou a B? Repita nas três."
4. **Testes que o André registra:** status 200, noindex quando for o caso, CLS 0 carregando e rolando, sem rolagem lateral de 320 a 1920 px, Chrome e WebKit, links com UTMs/`fbclid`/`gclid` repassados, eventos do GTM, VTurb real quando houver regra de tempo. Minhas conferências seguem esse mesmo roteiro e salvam as saídas no repo.
5. **Página nova parte do Claude Design do André:** para as páginas de vendas e obrigado do CPX, ele refez o design no Claude Design e definiu que essas versões valem; as minhas prévias servem só como ponto de partida. Página nova: partir do design dele (ou do guia de estilo) e eu acrescento a parte técnica (webhooks, scripts, pixels, VK, checkout, WhatsApp, VTurb).

6. **VTurb e design systems (André, 26/12):** o André não sobe vídeos na VTurb e não tem acesso (quem sobe: em definição com a gestão, CPX-2369). Os design systems já criados estão acessíveis na conta da Íris no Claude; conferir no Claude Design antes da próxima página.
