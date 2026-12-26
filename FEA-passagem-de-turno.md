# FEA · Passagem de turno (atualizada pela sessão que sai, às 6h50)

- **Data:** 26/12/2026 (troca de turno 6h50 BRT)
- **Sessão que sai:** session_0117TgWSwcEHUfzaVejmoU87 · **Sessão que assumiu:** session_0117TgWVfceFKeCwEhZtmsXk (ASSUMI enviado 26/12 6h53)
- **Última vigia (UTC):** 2026-12-26T02:50:20Z (vigia desligada de 0h às 7h BRT; a primeira vigia das 7h cobre a noite inteira desde esse horário)
- **Triggers ligados à sessão que sai (session_0117TgWSwcEHUfzaVejmoU87):** plano B trig_01KWXMhH3jft3nSJVRtZfHQj · ronda de retornos trig_01LAFszLcEvYoePW1WsgX8w8 · troca de turno trig_01McBaaUPuraAn3sTTwz7Y93 · checklists trig_01MHFXkC8cwbLtNYA6fuWdZ4 · ronda semanal de páginas trig_01LRvYCE3wRB2NH56v4NW3AR · aprendizado com a Copy trig_01Jo3C73MDokGHKbUXmatkHn · Hotwebinar trig_01Bzsn9qDagnm97r4wDdAZGq · aprendizado diário trig_01GqCmRPWJ1hS3YW6TzoLyU6 · vendas ao Dr. João trig_01W6GKPn8V9R1QJEo73aG1wj · low ticket ao Luca trig_0197hgAesdoZZTgsMT6FxhBQ · pendências de 26/12 (único, HOJE 9h13) trig_01LQfhVhNt8iuKPfZ3FMt3Uk · recriar ronda do André (único, 27/12 21h13) trig_01Nufpbw42qZ85kK2pcEh8jG. Ronda do André original trig_01E3JLEzNNK3NEaH83NbiXE6 segue desligada
- **Caminho:** o repositório clona em /home/user/fea; os prompts dos triggers usam /home/user/FEA. Ao assumir, criar o atalho `ln -sfn /home/user/fea /home/user/FEA`
- **Recesso:** Elite Mentoring em recesso de 24/12 a 04/01; o grupo segue só observar
- **26/12 (sábado):** às 9h13 o trigger único solta as pendências seguradas do feriado (Vivi ManyChat 2355a, André 2328 e 2329, PLX 2353, Jaqueline link de 28/12). Feriado acabou: time volta a receber mensagens em horário comercial

## 25/12 (feriado) · resumo

- Reports das 8h saíram normalmente: vendas ao Dr. João (GERAL-2357) e low ticket ao Luca (GERAL-2359, 30 min atrasado). A Keila não respondeu à pergunta de segurar os reports no feriado.
- Luca perguntou três coisas no privado, todas respondidas e registradas: ascensão low ticket para o CPX (GERAL-2360), CPA e ROAS desde o upsell de 17/12 (GERAL-2362; ROAS defensável 1,84, geral 4,25 inflado por produtos sem custo no dash) e vendas do Natal (GERAL-2363; 43% abaixo de 24/12 no mesmo horário).
- A transcrição automática de áudio do uazapi estourou o limite diário (25/12 19h19); transcrevi com faster-whisper local (pip install faster-whisper; converter com ffmpeg para PCM 16 kHz antes, o av da instalação não abre mp3).
- A sessão reiniciou 4 vezes (crons sumiram); o plano B recriou e eu cobri as janelas paradas, sem mensagem perdida.
- Aprendizados (GERAL-2361): erros 85 (ID de sessão de memória) e 86 (horário de cabeça); CPX Latam = produto 6702892.

## Aberto (detalhe em FEA-pendencias-resposta.md)

- GERAL-2343: extração das conversas da Digisac (23.742 atendimentos, em /home/user/fea-export-digisac, fora do repo, com dados pessoais): aguarda ok da Keila para subir numa subpasta fechada só para ela e a Gabi. A pasta Mapeamento de gestão abre para 33 contas. Atenção: a extração fica só no servidor da sessão que sai; se a sessão nova não tiver a pasta, refazer a extração depois do ok (scripts no scratchpad da sessão antiga não ficam)
- GERAL-2340: diagnóstico do grupo Elite Mentoring entregue (5,4/10, item 1 corrigido: link certo é club/elite-mentoringfea). Faltam os 4 materiais omitidos e a conversa de 02/11 a 09/12
- GERAL-2341: análise Hotmart da mentoria entregue (4,1/10); resgate dos 13 que nunca entraram depende da gestão; formulários dos mentorados: pedir acesso
- GERAL-2339: quem faz o teste do ManyChat (comentar EU); depois conferir UTMs e avisar a Automação
- GERAL-2333 e 2332: Raio-X, Apps Script ou Automação; o André espera
- GERAL-2328 e 2329: rascunhos de lembrete ao André (VTurb e design systems) aguardando ok
- ELITE-2262, 2290, 2294, 2295, 2310 (aprovações da Gabi), 2306, 2277, 2317, 2318, caso R$ 23 mil, 2322
- Ronda do André PAUSADA até 27/12 (Keila); volta 28/12 9h17
- Thumbs do YouTube de 28 e 30/12 já entregues à Jaqueline

## Lembretes de 23/12

- Regras novas: diagnóstico com critério de empresa premiada; grupo Elite Mentoring só observar (trava bloqueia); link quebrado só com teste meu; dado pessoal só em pasta conferida; thumb não espera link prometido. Erros 81, 82 e 83 em FEA-erros.md
- Second brain da mentoria com 14 fichas (merge 3db79fb): só sob demanda
- A sessão reiniciou 2 vezes em 23/12 (crons apagados); o plano B e o SessionStart recriam

## 24/12 (sessão session_0117TgWUDBspccSqKCcc6eGn)

- Keila 17h54: "Tudo dia 26". Lembretes à Vivi (2355a, ManyChat), ao André (2328 VTurb, 2329 design systems), demanda do PLX (2353) e pergunta à Jaqueline (link de 28/12) saem só em 26/12, pelo lembrete único trig_01QhJs3Lkx1eEd56cyfEVy65 (9h13 BRT). Em 25/12 não enviar nada ao time.
- Erro 84 (número inventado no mencionar): a trava agora barra número que não está em FEA-pessoas-e-numeros.md.

## Noite de 24/12

- Vigia até 23h50 BRT sem nada que peça ação: só mensagens de Natal (Franciele no comercial, Letícia no GERAL), não respondidas (feriado e depois das 22h).
- Ronda de aprendizado com a Copy de 24/12: nenhuma copy minha no dia.
- 25/12: feriado, nada ao time. 26/12 9h13: lembrete trig_01QhJs3Lkx1eEd56cyfEVy65 solta as pendências.

## TURNO PASSADO (26/12 6h56)

Triggers agora ligados a session_0117TgWVfceFKeCwEhZtmsXk (conferido em list_triggers): plano B trig_01UBjd6qTtrdGaLq66zdvY6w · ronda de retornos trig_01DPd1ZxqgtJFgkZj3mLdxcx · troca de turno trig_01Ptm5xXoThm185aLvfXLSaZ · checklists trig_01EkgVxuct6ympktBtLSD2ym · ronda semanal de páginas trig_01Nhde6ZGzpemHMEYmJhJ3Gk · aprendizado com a Copy trig_01VER5mVMXaAua3Jd3JK6mwd · Hotwebinar trig_01JSfaGJb1UGo5yLEorgEXeg · aprendizado diário trig_01Y4ZWHaWG5WCVsxDxa2mw3W · vendas ao Dr. João trig_012iugaAUMMNmMU9Wrfyb6Y4 · low ticket ao Luca trig_016CoksaeoQfFzzj7EueR1bV · pendências de 26/12 (9h13) trig_01WX8yDGpmmmzcwNVRHdGyPY · recriar ronda do André (27/12 21h13) trig_01HxHZr2pPgKYKgpC5nCFNXg. Crons de vigia desta sessão: 1529c1c3, adfc42af, 1f803e5e (recriados 7h11 após reinício; os de 6h53 sumiram).
