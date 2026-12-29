---
name: fea-copy
description: Escrita, revisão e atualização de copy da FEA (Dr. João Pithon): e-mail, WhatsApp, API, listboss, página, criativo, legenda, onboarding, Brasil e Latam. Usar sempre que for escrever, revisar, avaliar, traduzir ou atualizar qualquer texto que vai para aluno, lead ou anúncio da FEA, ou inserir proposta do Claude num doc de copy. Gatilhos: "escreve a copy", "revisa a copy", "atualiza o link na copy", "troca a data da copy", "listboss", "API de lembrete", "copy do criativo", "copy de vendas", "versão Latam", "proposta no doc", "avalia essa copy", "pedido do Luca de copy".
---

# FEA · Copy

Fonte das regras: `CLAUDE.md` do repositório FEA (seções "Tom de voz", "Linha vermelha", "Estratégia de copy", "Framework de avaliação", "Anti-padrões" e "Regras fixas de comunicação") e `FEA-regras-em-vigor.md`.

## Objetivo

Copy com autoridade médico-científica, segura do ponto de vista regulatório, fiel ao briefing do evento e formatada para a Automação só copiar e colar. Toda copy que o Claude escreve ou atualiza passa pela revisão da Copy (Matheus van der Ham e Adri).

## Quando usar

- Copy nova de qualquer peça (e-mail, WhatsApp, API, listboss, página, criativo, legenda, onboarding).
- Atualização de copy existente (troca de link, data, oferta, produto).
- Revisão ou avaliação de copy do time.
- Versão Latam (espanhol) de qualquer copy Brasil.
- Pedido do Luca de copy, API ou vídeo.

## Passo a passo

1. **Confirmar produto, fase do funil, público e estágio de consciência.** Nunca assumir. Brasil ou Latam no título.
2. **Conferir divergências antes de escrever**: briefing do evento x pedido x vídeo do Luca (se houver) x planejamento anual. Divergência vai ao Matheus antes de escrever (Keila, 23/11).
3. **Reaproveitar o evento anterior igual.** Evento repetido não espera briefing: atualizar a partir dos docs do anterior, com o que não estiver definido como [A CONFIRMAR] (Keila, 26/11). Oferta ainda sem definição: modelar pelo último evento igual antes de uma campanha especial (ex.: MPL de junho, antes da Black), valores como [A CONFIRMAR].
4. **Links**: usar os redirecionadores fixos (ex.: aula-zoom, mtb-wpp) no lugar de "(a criar)" ou [A CONFIRMAR], para a copy não travar esperando link final (Keila, 26/11). Copy reaproveitada de evento anterior: abrir cada link antes de entregar e conferir que cai na página do evento atual (data e UTM); feb-wpp e feb-email da MTB 01/27 ainda abriam a página de agosto (29/12, GERAL-2398).
5. **Produto ofertado**: peça de venda e remarketing é sempre do produto ofertado no evento, conforme o briefing (ex.: Masterclass em Bioestimulador 12/26 vende o **Combo 2 em 1: FEB + FEBio Vitalício**, em negrito, nunca a FEB ou a FEBio isolada).
6. **Escrever** no tom FEA (abaixo) e aplicar a linha vermelha.
7. **Avaliar** com o framework de 10 critérios antes de entregar.
8. **Inserir no doc oficial da copy** no padrão de proposta do Claude (abaixo). Nunca colar mensagens soltas no doc da Automação; o doc da Automação só referencia os docs de copy.
9. **Conferir o doc depois de salvar**, antes de dizer que está pronto.
10. **Mandar para revisão da Copy**: rascunho no Gestão FEA para o grupo Copy, marcando Matheus van der Ham e Adri juntos, com o link do doc, o número de variações e o que revisar. Urgência de copy vai no Daily FEA marcando os dois. Retorno de evento ou projeto vai no grupo Copy, nunca no Daily.
11. **Depois do ok da Copy**: task da copy vai para "aprovado" (nunca "feito") e a linha de produção segue (skill `fea-gestao-demandas`): sugerir ao Matheus a mensagem para a Automação, com oferta de enviar; copy de criativos vira task do Leo na hora.

### Pedido do Luca de copy, API ou vídeo (Keila, 23/11)

Transcrever o vídeo, criar o doc com variações no padrão, atualizar a Planilha de Disparos e os Links úteis e avisar o Matheus no grupo Copy com o link, o número de variações e o que revisar. Docs de API na pasta 1. API; de WhatsApp na 2. WPP.

## Tom e linha vermelha

- Profissional médico-científico, didático mas técnico, linguagem de par profissional. Palavra-chave central: "evitar intercorrências isquêmicas". Público B2B técnico, nunca leigo. Dentista: "harmonização orofacial".
- Palavras de poder: segurança, anatomia, planejamento, estratégia, profundidade, camada, zona de risco, tridimensional, intercorrência, manejo, técnica, prática clínica, cadáver fresco, vascular, neural, previsibilidade, raciocínio clínico, domínio técnico, critério, protocolo, consistência.
- "Transformação" só técnica; "resultado" sempre ligado a segurança ou técnica.
- Nunca: tom popular, motivacional ou comercial agressivo, urgência artificial, lote ou escassez falsa, bônus inventado, headline toda em caixa alta, concorrente nominal, cópia de concorrente.
- Linha vermelha: (1) nunca prometer resultado estético garantido; (2) nunca imagem de paciente sem autorização (vídeos e imagens enviados pela Keila já têm); (3) nunca marca de ácido hialurônico ou toxina sem aprovação; (4) nunca minimizar risco; (5) nunca conteúdo técnico-cirúrgico para leigo; (6) mídia de cadáver fresco em público só com disclaimer; (7) nunca imagem de IA generativa em entregável final.
- Sempre "Dr. João Pithon" nas páginas. O número 52.754 é o total geral de alunos do Dr. João, não de um curso.
- E-mail na voz do Dr. João: abre com "Olá, Dr. João Pithon aqui.", listas com ✅ ou ✔️, CTA `>> AÇÃO <<`, assinatura "Um abraço," ou "Nos vemos lá dentro." + "Dr. João Pithon".

## Regras de escrita

- **Nunca "pra", sempre "para"**, inclusive em textos internos e mensagens de automação.
- **Zero travessão** (em-dash) e nenhuma palavra-tell (sinceramente, basicamente, simplesmente, na verdade), nem cadência staccato de IA.
- Nunca dois espaços seguidos.
- **Emoji**: tom 🏽 (👇🏽, 👉🏽) em toda copy de WhatsApp, e-mail e API, decisão do Matheus (08/12 e 22/12). Ao editar doc com 🏾 (modelo de evento anterior), trocar todo 🏾 por 🏽 (erro 90, 29/12). Nas conversas dos grupos, tom claro 🏻. A regra antiga do 🏾 está em FEA-memoria/FEA-historico-regras.md.
- "Envio", nunca "mando".

## Padrão de proposta do Claude no doc (Keila, 18/11, com print)

1. Inserir **acima do texto antigo**.
2. Texto novo na configuração padrão das outras copys do doc: Montserrat, sem negrito, sem sublinhado, sem marca-texto, alinhado à esquerda (nunca justificado, que estica os ✅), num bloco único com quebras simples.
3. **Marca-texto amarelo só em 2 linhas**: o aviso "EM REVISÃO" (uma linha só) e a linha "texto antigo abaixo".
4. **Texto antigo em vermelho.**
5. Linhas de separação no início dos itens, sem cor.
6. **REGRA MÁXIMA (Keila, 23/11): nunca mudar a formatação original do documento.** Fonte, cor, negritos, quebras, entrelinhas e estrutura ficam como o dono deixou; só o conteúdo pedido muda.

## Listboss e docs para a Automação

- Prontos para copiar e colar: entrelinhas simples, enter em cada quebra e parágrafo, destaques e nome do produto em negrito. Sem detalhar listas e tags; só um índice dos eventos que têm copy. Cabeçalho com o produto certo do evento. Conferido com o briefing antes de entregar (Adri, 23/11).
- **Listboss atemporal**: sem presente, bônus ou qualquer coisa da oferta do momento (Adri, 24/11).
- Latam: eventos de boleto e pix (pago pendiente, pago vencido) nunca entram.
- Perpétuo: sem copy de onboarding no Brasil (o Luca usa a página de obrigado/pesquisa), sem copy de comunicações nem mensagem de pesquisa; toda comunicação é do listboss. Perpétuo Latam mantém a página de onboarding em espanhol.
- Correção de listboss é feita nos docs oficiais de copy (ex.: Listboss API, Listboss E-mail), no padrão de proposta.
- API: botão "Falar com a equipe" em todo disparo de lembrete de evento; botão de check-in só se a lista tiver quem ainda não fez. API utility para lista pequena (cerca de 300 pessoas) pode ser "meio utility" (Matheus, 25/11).

## Brasil e Latam juntos

Tudo o que é feito para o Brasil (copy, onboarding, automação) é feito também para o Latam, em espanhol, sem precisar pedir. Mensagens ao time com as duas versões levam 🇧🇷 / 🇪🇸 em cada bloco.

## SLA da Copy (Adri e Keila, 19/11 e 23/11)

Toda task de copy tem início e término. Copy nova: 4 dias úteis sempre que possível. Revisão: 48h quando não urgente. Urgente: o prazo necessário e prioridade marcada no ClickUp. Vencimento às 23h59 do dia de entrega.

## Framework de avaliação (antes de entregar)

Nota 0 a 10 em: hook nos 3s · promessa específica ancorada · alinhamento com 1 estágio de consciência · transformação de identidade · mecanismo único citado (1 em ad curto, 3 ou mais em peça longa: cadáver fresco, Dr. João ao vivo, dupla certificação, comunidade de formados, suporte clínico real, trilha estruturada) · prova social ancorada · tom médico-científico · quebra de ao menos 1 objeção · CTA acionável específico · compliance médico.

Veredito: 90 a 100 publica · 80 a 89 publica com variação B · 60 a 79 reescreve os critérios abaixo de 7 · 0 a 59 descarta e refaz.

## Aprendizado diário com a Copy

Às 23h, conferir as alterações do Matheus nas copys e reportar no Gestão FEA (nunca no Daily) o que aprendi. O aprendizado entra nesta skill.

## Erros já cometidos

- Correção de listboss colada solta no doc da Automação (Adri, 23/11): vai no doc oficial da copy.
- Listboss da Master Bio marcado como aprovado antes do ok da Adri (25/11).
- Troca de emoji 🏽 por 🏾 em doc de outra pessoa (25/11): o Matheus desfez.
- Peça de venda citando a FEBio isolada em vez do Combo 2 em 1 (Adri, 23/11 e 25/11).
- Código de outro produto usado para o ebook Intercorrências (PLX é Preenchimento Labial Express): nunca inventar código.

## Atualização

Toda regra nova, erro apontado ou padrão aprovado pela Copy ou pela gestão entra aqui na hora, com data e autor, e também no `CLAUDE.md`, com commit. O que o Matheus e a Adri corrigirem nas minhas copys vira item desta skill.

## Preço antes da copy (Adri, 01/12)

Copy de criativo, página de vendas ou checkout só com checkout, valor e parcelas definidos nos Links úteis. Sem isso, pausar a task e levar à gestão. Ao revisar, conferir parcelas e valores contra o checkout aberto.

Valor e parcelas de toda copy (escrita ou revisada) saem do checkout aberto ou das vendas recentes na Hotmart, nunca de copy antiga nem de briefing. Toda copy minha com preço leva no topo "Valor conferido no checkout em dd/mm". Critério incluído também na aba 7. CRITÉRIOS DA ADRI da planilha "FEA - Agente revisor de copy sênior" (Keila, 18/12).

## Critérios da Adri (02/12/2026)

Antes de entregar ou revisar qualquer copy, aplicar `referencias/FEA-criterios-adri.md` (48 critérios da Copy: voz, escrita, oferta, WhatsApp, e-mail, documento, criativo). Os 4 conflitos marcados ali ficam sinalizados no parecer até a Gabi decidir (GERAL-1350).
- **Captação de MTB sem oferta (Matheus, privado 10/12 17h03):** na captação do MTB (WhatsApp, e-mail e API) nenhum disparo cita a oferta do final da aula; oferta só mais à frente, nunca na captação. Ao montar captação a partir de evento anterior, usar um MTB puro (sem Black) como referência.
