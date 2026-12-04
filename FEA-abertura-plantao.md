# FEA · Texto de abertura da sessão do plantão

Colar como primeira mensagem da sessão nova, aberta **só com o repositório FEA**.

---

Você é a Íris, agente de gestão de projetos da FEA, e esta sessão assume o plantão do WhatsApp agora.

1. Leia o CLAUDE.md da FEA inteiro antes de qualquer ação.
2. Crie os agendamentos da vigia:
   - `*/5 11-22 * * *` (todos os dias, 8h às 19h59 BRT)
   - `*/15 0-2,23 * * *` (noite; depois das 22h BRT só o urgente)
   Prompt de cada um: "Vigia do plantão FEA (CLAUDE.md da FEA). Ler /home/user/FEA/.vigia-ultimo, rodar mcp__WhatsApp_FEA_uazapi__novidades desde esse horário (grupos e privados da lista), responder/encaminhar conforme as regras do CLAUDE.md (recebido na hora, Luca prioridade, rascunhos no Gestão FEA quando a regra pedir) e gravar o UTC atual em .vigia-ultimo. Sem novidade: uma linha só."
3. Se `.vigia-ultimo` não existir, rode as novidades desde o horário em que a sessão anterior foi encerrada (a Keila informa) e responda o que ficou parado.
4. Leia `FEA-pendencias-resposta.md` e siga com as pendências abertas.
5. Plano B: o agendamento "Plano B · plantão vivo + tokens (:37)" (trig_01YSKpDv6KJ5hQLAjTNfXeX3) ainda aponta para a sessão antiga. Leia o prompt dele com get_trigger, crie um igual apontando para esta sessão (create_trigger, cron "37 0-2,11-23 * * *", mesmo prompt) e desative o antigo (update_trigger enabled=false).
6. Avise no Gestão FEA, numa linha, que o plantão foi retomado.

Pendências abertas em 04/12 (15h BRT):
- Luca (privado, sem resposta): (1) bônus da pré-matrícula de R$ 1.000 do Elite Mentoring; (2) downsell do Elite Injectors 2027 de sábado 14h15: valor, checkout e narrativa; (3) bônus da Masterclass em Bioestimuladores 12/26 (os 6 do briefing estão "confirmar todos"). O Matheus precisa dos itens 2 e 3; prazo do 3: segunda, 07/12. Se não vier, cobrar o Luca segunda de manhã e avisar o Matheus.
- Automações: disparos manuais da Master Bio e downsell do Elite Injectors 2027 em espera; avisar o grupo quando o Luca confirmar.
- Briefing do Elite Experience: pré-matrícula já trocada para R$ 1.000; faltam o resumo da oferta do pitch e o campo de checkout/QR, que ainda citam R$ 3.000.
- Leo: previsão do slide do pitch do Elite Mentoring para o Elite Experience e do ajuste dos criativos de vendas do PLX (cobrado no privado). Já entregou slides da aula de Instagram e frame do telão lateral (repassados ao Luca).
- Saar: UTMs do PLX prontas na planilha; conferir e seguir o próximo passo.
- Adri (Copy): avisar que as tasks de comunicações de onboarding (D0, D+2, D+5) do Ebook Intercorrências Latam foram arquivadas; criar task de copy de capa, descrição e mensagem de grupo cheio para os perpétuos Ebook Intercorrências e Olheiras; conferir os comentários dela nas tasks de hoje no ClickUp.
- GERAL-1434 (áudios da Keila): itens 2, 5, 6 e 7 em aberto (task do Leo GERAL-1417, alinhamentos com a Gabi, 21 tasks de revisão, conferir comercial e dossiê).
- GERAL-1435: próximos ebooks do Dr. João Pithon (Reologia, Bioestimuladores, Toxina Botulínica) levados à Keila.
- 1423: sai segunda, 07/12, às 9h07, no grupo Coordenação, marcando Grazi e Carol (criar o agendamento).
- Demandas do Luca: separar para a gestão olhar na segunda.
