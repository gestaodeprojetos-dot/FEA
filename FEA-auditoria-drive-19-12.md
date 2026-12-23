# FEA · Auditoria do Drive e dos Links úteis · 19/12/2026

Só leitura: nada foi alterado, movido ou apagado. Drive compartilhado "FEA ACADEMY" (`0AHC_vBmb5PAsUk9PVA`). CPX só registrado (a Gabi está organizando).

Legenda da última coluna: **Íris** = arquivo criado pelo conector (canMoveItemWithinDrive = true), eu consigo mover. **Gabi** = criado por outra conta, o conector recusa; precisa mover pela tela ou pelo script.

Link de qualquer arquivo: `https://drive.google.com/open?id=<ID>`

---

## 0. Achado de segurança (prioridade máxima)

| Problema | Arquivo | Onde está | Quem |
|---|---|---|---|
| Credencial OAuth do Google solta na pasta de produto (client secret, visível para quem acessa o Drive) | `client_secret_2_862226327922-...apps.googleusercontent.com.json` · `1n6CThike3jfuRZwZ4GEdj-zlZ32nszZT` | 2. Produtos / Ebook - Intercorrências (raiz) | Keila/Gabi decidem: tirar do Drive compartilhado (não é caso de mover para subpasta) |
| Relatório com dados de alunos (LGPD) fora do Drive compartilhado | `FEA-relatorio-formas-de-pagamento-2026` · `1OM6PA3M9BC1dHDbJciyDPQboa0tmIaxJjjV31GpV2Ew` | raiz do Meu Drive da conta gestaodeprojetos@ | Destino sugerido: 1. Gestão / Mapeamento de gestão (`12lKKHNTGAQ6mnny3YXT-vz02iBqb-JQl`). Íris tenta; se recusar, Gabi |
| Doc de acessos fora do Drive compartilhado | `FEA-Acessos (organizado)` · `1KSRACrit2-9BeiIkBQkkMYhFX_tCbbhCHCAJopx7Klw` | raiz do Meu Drive | Keila decide o destino (conteúdo sensível) |

---

## 1. Raiz do Drive compartilhado e pastas-mãe

| Problema | Arquivo / pasta | Onde deveria estar | Quem |
|---|---|---|---|
| .docx solto na raiz | `Termo de Comparecimento - Elite Injectors Congress.docx` · `1V2fw5Zl8JQr-TJ-SiBGxGda3bb7vupyo` | 2. Produtos / Elite Injectors Congress (`1WKulNLoaIUWp6GtKFvOTw2MnNtmrLFfS`) | Gabi |
| Pasta técnica do Claude na raiz | `FEA-agente-reserva-export` · `1nuHJeUXkJHhO-kYiCC2DVRHGv1R_eKCQ` | dentro de 1. Gestão FEA / 1. Gestão | Gabi |
| Não existe pasta "Perpétuo": os perpétuos BR ficam soltos em 2. Produtos, misturados com 35 pastas (FEC, FEEL, ATSD, CAC, "videos fep ed 3", "Controle de Aulas"...) | 2. Produtos `1ztwjgguHK3VdDHG-j2E5CL4ViGglwpv-` | Decisão da gestão: criar "Perpétuos Brasil" ou manter e só padronizar nomes | Gabi/Keila |
| Arquivos soltos na raiz de 2. Produtos | `[JOÃO PITHON] DADOS DE PESQUISA DE LEADS - [PG-OBRIGADO] CTX - Protocolo Glabela -> Clint` `1zlO6vme5s8MrtytzWLF7RJnl4TiFTCmVvMrdAB1g-RE` | CTX - Glabela / 8. Automação | Gabi |
| | `[JOÃO PITHON] DADOS DE PESQUISA DE LEADS - EBOOK OLHEIRAS` `1ET7jbR3Qy894_rOIsN2pxg6SI4oJAsl-mt7Pt_oUnt0` | Ebook - Preenchimento de Olheiras / 3. Pesquisa | Gabi |
| | `[JOÃO PITHON] TAGS DA CLINT - PERPÉTUOS LOW TICKET` `11r0Gvs8IpbpiOK_EsvkmcBOVL8BGEy-_O7DgARJUelw` | 1. Gestão FEA / 6. Perpétuo | Gabi |
| | `[JOÃO PITHON] CHECKLIST LOW TICKETS · LISTBOSS (atualizado 12/12)` `1RmvcfK7Tmn8-x74Hx0uTimWmq1JylerProTUZ1KqCqQ` | 1. Gestão FEA / 6. Perpétuo | Gabi |
| Duplicado antigo solto | `[ANTIGA - usar a atualizada] CHECKLIST LOW TICKETS · LISTBOSS (11/12 manhã)` `1QnFP4Xlcp3hbxkQZC85aXmxbh_K-GhhEjBY50HxKdC8` | 1. Gestão FEA / 6. Perpétuo (ou arquivo morto) | Gabi |
| Planilha antiga sem uso aparente | `Links Páginas ativas` `1n8tcgaJgDPj13mpMglVJGPrl1A3Om6pbm-IadpjXKKI` (última edição 30/07) | Avaliar se ainda vale; se não, arquivo morto | Gabi |

---

## 2. Perpétuos Brasil

Nenhum nome de pasta diz "Brasil" (padrão Brasil x Latam): `Ebook - Intercorrências`, `Ebook - Preenchimento de Olheiras`, `CTX - Glabela`, `PLX - CURSO DE PREENCHIMENTO LABIAL EXPRESS`, `CPX`. Renomear é com a Gabi (conector não renomeia).

### Ebook Intercorrências Brasil (`1iLwperqVgcCFwRlflJABx4xHfxfJUzUo`)
| Problema | Arquivo | Onde deveria estar | Quem |
|---|---|---|---|
| **Latam dentro do Brasil** | `[JOÃO PITHON] EBOOK INTERCORRÊNCIAS LATAM - DADOS DE PESQUISA` `1pNPNkeoCM1RCb0555Q2BcDuAz1PJwUMSl6QB3uqwhvE` | está em 6. Automação (BR); vai para 8. Internacionalização / Ebook Intercorrências / 3. Pesquisa | Gabi |
| Credencial solta | client_secret .json (ver item 0) | fora do Drive | Keila/Gabi |
| Duas pastas de identidade visual | `5. ID Visual` e `FEA - Identidade visual · Livro Intercorrências` (`1ImCW6veYI7Nsi0XOot7w3lT2ipCD5NRL`) | juntar dentro de 5. ID Visual | Gabi |

### Ebook Olheiras Brasil (`1KZMvq-qP5lCxzBldIT1O8Hz2P_1dTvBS`)
Estrutura ok (0. PDF, 00. EDITÁVEL, 1. Copy, 2. Artes, 3. Pesquisa, 4. Tráfego, 5. Logo, 6. Automação, 7. Aulas). A planilha de pesquisa está solta em 2. Produtos (item 1).

### CTX Glabela Brasil (`1CsG9GhSb7NzmP2lCDFxq0frUIGxKqpHT`)
| Problema | Arquivo | Onde deveria estar | Quem |
|---|---|---|---|
| PDF solto na raiz | `FEA · CTX Glabela vendas B · design desktop e celular (02-12).pdf` `1MesaAjscqx9UbYfQUbMLaRaTeosxZspR` | 6. ID VISUAL (ou pasta de páginas) | Gabi |
| .docx solto na raiz | `Briefing CTX - Protocolo Glabela.docx` `1Gj3YDvRo5HSoOs-KW66JexdK8Y_WsJdO` | 3. Copy (não existe 0. PLANEJAMENTO no CTX); converter para Docs | Gabi |
| Numeração sem 2. e sem pasta de pesquisa | pastas 1, 3, 4, 5, 6, 7, 8 | criar "2. Pesquisa" ou alinhar ao padrão do PLX | Gabi |

### PLX Brasil (`1rfngZN318amPf1DWpafaykytdX8PtFL5`)
Numeração e grafia misturadas: `0. PLANEJAMENTO`, `1.COPY`, `2. ARTES`, `3. PESQUISA`, `4. TRÁFEGO`, `05.URA + SMS`, `06 . AUTOMAÇÃO`, `07. DOWNSELL`, `08. MASTERCLASS`, `IMAGENS`, `AULAS`. Padronizar (Gabi).

### CPX Brasil e Latam (só registro, Gabi trabalhando)
Ainda na raiz da pasta `CPX` (`1xSQ3Xa58EBFDbkCT_8Q5KNwBlG57Ygw8`): `Fluxo Manychat - CPX + FEB.docx` (`1qruW7TKOpttWsulxvGZYUg-V3X6Y-2R2`) e `Formulário de Matrícula CPX (respostas).xlsx` (`1-yQ3iUVDr3pHw8mAeEmAPOsv3dHEEVxX`). A pasta ainda se chama "CPX" (não "CPX Brasil"). A pasta Latam se chama `FEA-CPX Latam`, fora do padrão das irmãs (`PLX Latam`, `CTX Latam`).

---

## 3. Perpétuos Latam (8. Internacionalização `1Zf0FKoU6dxIXQNT9WPzsXsN88CDmbSiu`)

| Problema | Arquivo / pasta | Onde deveria estar | Quem |
|---|---|---|---|
| Nome sem "Latam" | pasta `Ebook Intercorrências` `1SCgycvKaW2xmpi75uWo7VpuQ0QV3Y3iS` | renomear "Ebook Intercorrências Latam" | Gabi |
| Nome fora do padrão | `Ebook olheiras Latam` (minúscula), `FEA-CPX Latam` | "Ebook Olheiras Latam", "CPX Latam" | Gabi |
| Doc solto na raiz | `FEA - Intercorrências Latam · textos para adaptar` `16h6k9gBh1mltf1U7q8w2myqsC-U3X8QVmE93WI5S_dI` | Ebook Intercorrências (Latam) / 1. Copy | Gabi |
| Planilha solta na raiz | `FEA-Inventario-QR-Livro-Intercorrencias` `1hqQtb_c3d7M8QPyw1VB69PRVQVUZX0dwPY4ElLuyCyU` | Ebook Intercorrências (Latam) / 0. PLANEJAMENTO (`1Nco08jexOn2LPPVyqFaGyd_3FqCZ2ceX`). Confirmar se é do livro BR | Íris |
| Duas pastas "00. EDITÁVEL" + "0. PDF" + "8. AULAS" ok; numeração do CTX Latam misturada | `1.COPY`, `05.URA + SMS`, `08 . AUTOMAÇÃO` | padronizar | Gabi |
| Olheiras Latam: pastas sem número | `Aulas traduzidas`, `7. PDF` (as outras usam 0. PDF) | padronizar | Gabi |

---

## 4. Lançamentos

### Pasta de lançamentos "2026" (`18ZDI9-zJwkiO7eCPyjJ-Og6gv5hLCFYH`)
| Problema | Arquivo | Onde deveria estar | Quem |
|---|---|---|---|
| 3 PDFs do Claude soltos (versões do mesmo dash) | `FEA-dash-comparacao-masters-bio.pdf` `1rqFGadYqDYLnbvUQdpkob0I778Tc-4ex`, `-v2.pdf` `1HB2AnXAIGIhkVaF4VaFtUC6ajLTFwi0z`, `TEMP-...-v3.pdf` `1nbMgDU4h4CUbwRG2AElXcaNq99FvhSz3` | 11. MASTERCLASS BIOESTIMULADORES 12/26 / 0. PLANEJAMENTO (`1eDtyeqR90JmTY8GbIUVRyeDTmlVAR6gF`); manter só a versão final | Íris |
| PDF solto | `Análise FEP 2.0 x BFV26.pdf` `1ptHXMUT9SQvIlBEFhSev4LmtcFX_Js6j` | 5. BLACK FRIDAY 10/26 | Gabi |
| .docx e doc soltos sem dono claro | `FICHA ANAMNESE NOVA.docx` `1GORnjYpYv5BwrlZks1peMhfjxamREtLM`, `Links Bio` `1FnptBICEyiFn2EZyFPmGVC4rRf1xYZuCMWUB6LW5dfw` | Gabi decide o evento | Gabi |
| Numeração quebrada | dois "1." (`1. IFF+10ML 04/26` e `1. Masterclass em Biostimulador de Colágeno`), sem "6.", `Masterclass em Anatomia - 06/26` e `FEA-MTB 11/26` sem número | renumerar | Gabi |

### Masterclass Bioestimuladores 12/26 (`1u5maLF5UoGRjbDxkQqp-NxYf0bsBnV4N`)
| Problema | Arquivo | Onde deveria estar | Quem |
|---|---|---|---|
| Pesquisa solta na raiz | `FEA · Pesquisa de leads · ... · Painel.pdf` `1e42SLCx9I_tqPmIeNS2Fsc3SWee7VKeI` e `... · Tabelas` `1lsgPcNezEjVYWmXg2UbqueTAqWf5fT_LLtobxFTAJlY` | 3. PESQUISA | Gabi |

### MTB 01/27, MPL 01/27, Desafio Full Face Na Prática 02/27
Estrutura padrão ok (0 a 8, BRUTOS e CRIATIVOS PRONTOS em 4. TRÁFEGO). Problema comum: **briefing duplicado em 0. PLANEJAMENTO** (Google Doc vivo + .docx antigo com o mesmo nome), risco de alguém abrir o desatualizado:
- MTB: `Briefing Masterclass Toxina 01/27.docx` `1pryB4aeGmsyk5VHEtLF4xeVIARJm4Y3V`
- MPL: `Briefing Masterclass Preenchimento Labial 01/27.docx` `1cZAIbvHm4II4Rp5zqy6YyjeBw61IQ2xX`
- Desafio: `Briefing Desafio Full Face Na Prática 02/27.docx` `14rhg7s3x5mOL_qLeGJNVcgO9L-JSeQwq`
Sugestão: Gabi renomeia para "[ANTIGO] ..." ou move para arquivo morto (Gabi).

### Elite Experience 12/26 (`19EcKlX3rmF4L-l-DHU4sjb7B4hq_caaW`)
| Problema | Arquivo | Onde deveria estar | Quem |
|---|---|---|---|
| Docs do Claude soltos | `FEA-Roteiro-video-IA-Elite-Experience-A-missao (para Luca)` `1JSJ9UxhanOfBfG7c-UMWrLtW22TpniLKtEp-gElIKPY`, `[SUBSTITUÍDO] FEA-Ideias-de-roteiro...` `1ZuhtDWanl_XdrCE_KZA2Jbm5f7y_KkeeqJxoq7OHADE`, pasta `FEA-video-ia-elite-missao (materiais)` `12OLsGnsjJmXvtFQHlCD9A9ZkzPy_aFxX` | 13. VÍDEOS (`11HsMyvnzvg8lw6qPDPGw3wckVf_5rxgf`) | Íris |
| Planilhas soltas | `Aplicações - Elite Experience 12/26` `121Ev2d1eN-0cAJmyajbKkxRZQ62mMs-1ff1fLA6sHdE`, `Controle de Ingressos` `1G1rbAN1uwtmAxyYS5pNDsC8KKFaozfPI747tBEW9-Gk` | 11. DOCUMENTOS & PLANILHAS (a Central de documentos pode ficar na raiz) | Gabi (regra: nunca mover planilha sem ok) |
| Duas pastas de vídeo com números diferentes | `13. VÍDEOS` e `14. VÍDEOS` | juntar | Gabi |
| Pastas sem número | `Luca`, `Manual do Aluno - Elite Experience`, `FEA-Palestrantes · fotos e bios` | numerar | Gabi |
| Pasta-produto paralela ao evento | 2. Produtos / `ELITE EXPERIENCE` `1jdEIYw04u0dpbA445a5y75jvPDIh3AgP` com `Cópia de Copie Manual do aluno Elite Injectors Congress` `18O4d0lAw0YrFzucsaLK66ZZAwWiLxOZQtMlx8uHocAQ`, `Flavio`, `AULAS JOAO PITHON` | decidir se é pasta de produto ou duplicata do evento; o "Cópia de" vai para Manual do Aluno | Gabi |

### Elite Mentoring (`11i8oYauC4wXK21ORK_-RSTODy0TuK4n8`)
| Problema | Arquivo | Onde deveria estar | Quem |
|---|---|---|---|
| PDF solto | `Elite Mentoring · Sessão Estratégica · escopo (Sabrina, 30-11).pdf` `1GfrGojli8fRRY_M9u8m4abaX4hnUpZOK` | PERPÉTUO / 0. PLANEJAMENTO | Gabi |
| Pasta solta | `PRINTS DEPOIMENTOS · Remarketing Diagnóstico (ADS 088)` `1ibvPIUelp2vyHE7XQYho_8vRo3ICWnTR` | PERPÉTUO / 4. TRÁFEGO (`1qr_-M4LE8x_2_ZIbbe-8u-41APvoYdUu`) | Íris |
| Doc solto na raiz de PERPÉTUO | `FEA - Mapa da página de diagnóstico · Elite Mentoring · 16/12/2026` `1IgmlAaIknQ1UlUmNMcowfUSdGkHh2JFpZGzjOfwVV1c` | PERPÉTUO / 6. PÁGINA DE VENDAS (`1I2qvQOzBke2wkM-LGwhwpPaiI5nkwOIx`) | Íris |

### Webinário Gravado FEB Latam (Lançamentos Latam / 2026 / FEB Latam, `1PCzXI1aflKnAquekTVjP2TJWo8GgXvx1`)
| Problema | Arquivo | Onde deveria estar | Quem |
|---|---|---|---|
| .xlsx soltos (não editáveis) | `Plano de disparos - LATAM .xlsx` `1rDRo9A7e_5765jGZawo00okB1gCw7bJR`, `chat-de-comentario.xlsx` `1Su0tymgxTS0BDqpgMvPjMLmDDJSqf4B7` | 15 . AUTOMAÇÃO e 16. HOTWEBINAR; converter para Sheets | Gabi |
| Doc e planilha soltos | `Doc para captação - Automação` `1vrP_LZd8V-8koiB2tZJBB85kZ8hwS7lmlI-9MiNvsuA`, `Demandas LATAM` `1TI6SGP_X_VOw5XaIdLKp-ZZtaLSiK1_CcSqGhdCJasU` | 15 . AUTOMAÇÃO e 8. OPERAÇÃO | Gabi |
| Pastas de download do Drive (zip extraído) | `Perpétuo FEB-20260703T212506Z-3-001`, `Webinário-20260703T212426Z-3-001`, `SLIDES` | dentro de 14. REFERÊNCIAS + MATERIAIS | Gabi |
| Grafia | `15 . AUTOMAÇÃO` | "15. AUTOMAÇÃO" | Gabi |

---

## 5. Pasta 1. Gestão FEA (`1uJSLzLpOOPVT1VH3LHbNZbN33N1vxRiv`)

A regra manda salvar entregas em **1. Gestão** (`1JcG9mmLxsHnFKK0zEiaI9ojxZYJxRf-m`), mas 13 arquivos da Íris estão na raiz de 1. Gestão FEA:

| Arquivo | ID | Destino sugerido | Quem |
|---|---|---|---|
| FEA · CS e Suporte · Avaliação do robô do Digisac · 18/12 | `1oOmUKUUC4b7Qfan30VFXZY5LGBozZegQ4iCqZIsIP_Y` | 5. Suporte + CS | Íris |
| FEA · CS e Suporte · Robô do Digisac + agentes · 18/12 | `17uGFWlCQdsnAsS66dGznVFwtMH9QSzOsQfzuibl22NY` | 5. Suporte + CS | Íris |
| FEA-analise-cs-suporte-digisac-2026-12-16 | `1acIyv2Hb2XOAmDJiI1_H-o9PF3dJXELcvHszSoNqa3A` | 5. Suporte + CS | Íris |
| FEA · Guia de estilo do André para páginas novas | `17vV5O1jB2YiuDBSbtr3V53EHnnBVX49EaQgUl9Jyif8` | 17- Webdesigner | Íris |
| FEA · Processo de criação de páginas (esteira) | `1TFS8Ikmps_Rs5bXJkYF7XsT6Yj9jy4O0eaJT_VJMZyw` | 17- Webdesigner | Íris |
| FEA-PR49-MTB-0127-zoom-1440.png / -390.png | `1PwWTR8YG5V1ER6fesuSUFekvcbRCMQpL`, `1XB_0raJXH4uJIL_DeIIMMhePqg9Zds3j` | 17- Webdesigner | Íris |
| FEA-PR48-MPL-0127-zoom-1440.png / -390.png | `1u5gEnGfklQMc--U2n24c4OaMPm-jsaS0`, `14OvbzyeBloZN7Yx_2z120WbEpLPtvO_I` | 17- Webdesigner | Íris |
| FEA · Critérios gerais de revisão de copy (planilha) | `16IudctwyZf33oGHCftFijudHrFwP-T11FHkhmlNk9yw` | 15. Copy (planilha: pedir ok antes de mover) | Íris |
| FEA · Análise das pesquisas de obrigado · Low tickets Brasil · 17/12 | `1nuaHOTjY8slp8zp-9Xw1ZbReOeixGrDXUyABTaNWDTQ` | 6. Perpétuo | Íris |
| FEA - Revisão dos lançamentos de janeiro (MTB e MPL 01/27) · 16/12 | `1rDzvoOy2W51NlOQ1kuD_lB8701zLaCHC0mjyUqBHRRU` | 1. Gestão | Íris |
| FEA-video-fornecedor-recortado.mp4 | `1KPkV9S1WSgGb1IkFYGUIsLE_FbEpwtIE` | 16. Edição de Vídeo | Íris |

Outros soltos (Gabi): `Perfil-Luca.HEIC` `1RUAnjJePCKY8QPZdF4u6NgNMfEzSq912`, `Equipe . FEA.xlsx` `1XUhXZx2_F1s3FrnxWbIf8jiL1F6jEQGW` (converter para Sheets, ir para 1. Gestão). Pastas sem número ou com grafia diferente: `17- Webdesigner`, `Teste designer`, `Notas fiscais`, `Anestesia`, `Imersão Coreia`, `Lançamento DermaDream`, `Live injection...`, falta "9.".

---

## 6. Arquivos da Íris fora do Drive compartilhado (raiz do Meu Drive de gestaodeprojetos@)

A gestão não abre esses arquivos (regra máxima "documento sempre aberto"). O conector criou todos (canMove = true), mas a ida de Meu Drive para Drive compartilhado pode ser recusada; se recusar, Gabi.

| Arquivo | ID | Destino sugerido |
|---|---|---|
| Dossiê de prospecção v2 | `1l3LgLNnsAPlBcw0dRE5R3uu10xtPxs4dNb0EFCnhE7Q` | 4. Comercial |
| Dossiê de engajamento v2 | `1vUDCydqjdCtyEnfy-qt6wWH00UBb1sZSHq_uGNpqkb4` | 4. Comercial |
| Dossiê de fechamento v2 | `1f683WOG-jJKktRGj-2KjhyakKyjMeX9_py70Vu_BHFo` | 4. Comercial |
| Dossiê de follow-up e retorno v2 | `1u4i3fwdo_75mfTX2yFgj5BlfJ3NXHg4mxqQPjQJbQ5g` | 4. Comercial |
| Dossiê de relacionamento v2 | `1gLcpvLsUHKMX-XHo9MWoB-0yRVJurKAbecixzo823hE` | 4. Comercial |
| Dossiê de cobrança v2 (já existe cópia em 4. Comercial, `1_9nPgtH_...`) | `1ig-KFHDMCii7J4vy9wcmf1jWygXOqWVTDGsDaMJ6FqU` | duplicata: arquivo morto |
| Combo comercial v2 · mensagens validadas na Clint | `1mqveWgdge9oG9DL8c06HXaaBHNeTIAIpcneuJr_hRvY` | 4. Comercial |
| FEA · Concierge Elite · Pontos para avaliar | `1WQqI6vNLo2RMKEI-SGOKfRvxvZTTINVaqTv8kC5vPCk` | Elite Experience 12/26 / 0. PLANEJAMENTO |
| Roteiro de palco · Concierge · Luca (Elite) | `1IXNdK1kznGBnq5OnsZzdNG4glijU5PKuQodzpFrgM-c` | Elite Experience 12/26 / 0. PLANEJAMENTO |
| FEA-relatorio-formas-de-pagamento-2026 (LGPD) | `1OM6PA3M9BC1dHDbJciyDPQboa0tmIaxJjjV31GpV2Ew` | 1. Gestão / Mapeamento de gestão |
| FEA - Time parceiro (formulário) | `1rrE1FxocW4fpfyjMmqCNqlfDKLt-lsRTktLzDqubbH8` | 1. Gestão |
| Aulas FEP - nomes e links (Hotmart) | `1Ui3JaTc9fze22uHwNNIZUhrod_jFZfr8ucZCvgjLk4w` | 2. Produtos / FEP |
| FEP_indice_de_aulas_por_modulo | `1TNlUkVbasjvc5lgw-V9YBMeNbMlCzT_g09QD1n0uq1I` | 2. Produtos / FEP |
| pasta FEA-aulas-caso-clinico-ES-corrigidas | `1vdlfA3ctpuxRLdb2E3f-7g3GcaHP_et0` | 2. Produtos / FEP Latam |
| FEA Pesquisa Black Friday 2025 | `1jKd9LKBp57Pu-n8VlgTTyYWe9NAPSMS6cLNzYxWcjak` | 2026 / 5. BLACK FRIDAY 10/26 |
| CAPA WPP REABERTURA RELÂMPAGO BFV 11-26 (envio).png, FEA-capa-grupo-reabertura-relampago(.png, -v2-black.png) | `1bMx4gvLe3B7kqWhamdh2_lwwA5UN2QPc`, `1XgJ8gfQMO0qMjEewl21vHq0G9WfwfGcj`, `1bRqJIeqmwmUMiKiuu7MtHHbVsKCPLHnE` | 2026 / 5. BLACK FRIDAY 10/26 / 2. ARTES |
| pasta FEA-banco-imagens | `15kgdsmeLm5JCtp-aUuE46Nfx1e9vpvO0` | IMAGENS DR JOÃO |
| FEA-importados | `1FfqTdxIStXOvGYCQtPCVsfcvwLf5LoAzY1CPb-4USVk` | conferir conteúdo antes |

---

## 7. Links úteis

### Padrão e cobertura
| Produto | Planilha | Situação |
|---|---|---|
| Ebook Olheiras BR | aba EBOOK OLHEIRAS em Links úteis \| Perpétuo | ok, com ressalvas abaixo |
| Ebook Intercorrências BR | aba EBOOK INTERCORRÊNCIAS | ressalvas abaixo |
| CTX Glabela BR | aba CTX - Glabela | ressalvas abaixo |
| **PLX BR** | **aba "CLX - Labial" vazia** (esqueleto com rótulos copiados do CTX: "Listboss API - CTX", "Grupo de alunos CTX"); os links reais estão numa planilha separada "Links úteis PLX" (`1ULWuacRWD8s5nsqcQwgWUWVtvunAULkjbi17w_3IIYg`, 5 abas) | fora da regra "perpétuo BR = aba própria". Decidir: preencher a aba (com link para a planilha PLX) e renomear CLX para PLX |
| CPX BR | aba CPX | em organização pela Gabi |
| PLX Latam | `FEA-Links úteis - PLX Latam` | padrão (GERAL, COPY, ARTES, WEB DESIGNER, TRÁFEGO) |
| CTX Latam | `CTX Latam - Links úteis` (dentro de 0. PLANEJAMENTO) | padrão de abas; nome e local fora do padrão |
| Intercorrências Latam | `FEA-Links úteis - Ebook Intercorrências Latam` (dentro de 0. PLANEJAMENTO) | padrão de abas; local fora do padrão |
| **Olheiras Latam** | `FEA-Links úteis - Ebook Olheiras LATAM` | **aba única**, fora do padrão PLX Latam |
| CPX Latam | `FEA-Links úteis - CPX Latam` | padrão + aba velha "CPX LATAM (versão de 11/12)" |
| MTB 01/27, Master Bio 12/26 | com aba CPL | ok |
| **MPL 01/27, Desafio 02/27** | **sem aba CPL** | falta a aba CPL (Masterclass e Desafio têm aula) |
| Todos os lançamentos | nenhuma tem a aba do pacote "Enviar ao Luca" | regra de 18/11 |

Nomes das planilhas sem padrão: "FEA-Links úteis - X Latam", "CTX Latam - Links úteis", "Links úteis PLX", "Links úteis . IFF-5ml - Latam". Renomear não troca o link (pode ser feito pela Gabi).

### Linhas com problema
- **Olheiras BR**: "Página de Vendas" aponta para `ebook-pto-a`, mas os links traqueados de bio e ManyChat redirecionam para `ebook-pto-h//` (barra dupla), página que não está registrada na aba. 4 "Páginas de teste" sem nome. Só 2 canais traqueados (Intercorrências tem 5).
- **Intercorrências BR**: rótulo "LINKS PÁGINAS" com URL na mesma linha; "Página de Vendas versão curta" vazia; versão curta e longa (`/intercorrencias/` e `/intercorrencias-l/`) redirecionam (301) para a mesma página `lp.joaopithon.com.br/ebook-intercorrencias/`; "Ebook outra versão (talvez seja o mesmo)"; "Documento de automação" vazio; "Criativos em vídeo" duplicado.
- **CTX BR**: "Página de Upsell" vazia (2 linhas), "Banner checkout" e "Criativos" vazios; linha "Listboss Email - CTX" aponta para o doc de API (o de e-mail está numa linha sem nome); "Planilha de respostas" aponta para "Criativos para Tráfego" (a planilha certa está no bloco AUTOMAÇÃO); "Planilha Tráfego" aponta para a versão .xlsx; link bio BR sem vk_source/sck (o Latam tem).
- **CTX Latam**: sck sem separadores (`CTX-LATAMIGORGIGbio`); WEB DESIGNER com 3 linhas "Página de captura" vazias, onboarding e Zoom vazios (perpétuo não tem captura/Zoom; onboarding Latam é obrigatório).
- **Intercorrências Latam**: WEB DESIGNER diz "(ainda não publicada)" mas vendas e gracias respondem 200 no ar; "Página de Onboarding: pendente" sem responsável e prazo.
- **Olheiras Latam**: "pendente: página de upsell LATAM (André Vivas)" sem prazo; "pendente: páginas de teste LATAM" sem responsável e prazo; "Página de gracias y encuesta" repetida 3 vezes; 4 linhas vazias.
- **PLX BR (planilha própria)**: 5 linhas vazias de Active (lista, tags, lista de captação); "Briefing.docx", "Disparos - João Pithon .xlsx", "Doc para captação - Automação.docx" apontam para arquivos não editáveis; "Grupo de Alunos" duplicado.
- **CPX BR e Latam**: "VSL de vendas no VTurb" = "(a criar: Edição/Gabriela, prazo a definir pela gestão)": sem data.
- **MPL 01/27**: "Página de obrigado" `https://lp.joaopithon.com.br/preenchimento-labial/pesquisa` **dá 404** (captura e Zoom estão no ar).
- **Desafio 02/27**: GERAL com 30 linhas vazias (lançamento anterior, disparos, redirecionamento, grupos, Active, checkouts de lote, aulas, check-in) e WEB DESIGNER inteiro vazio, sem o "(a criar: responsável, prazo dd/mm)" que a regra exige.

### Teste de URLs (curl com cabeçalho de navegador, 19/12)
61 URLs testadas. Todas as páginas WordPress, redirecionadores traqueados e checkouts Hotmart respondem (200, 301/302/307 para o destino certo, Hotmart 202). Quebrados: `lp.joaopithon.com.br/preenchimento-labial/pesquisa` (404). Esperados 404 por PR em revisão: `lp.joaopithon.com.br/cpx/` e `/cpx-latam/` (registrados como "(a publicar: André...)").

---

## 8. Lista para o script da Gabi (formato `[id do arquivo, id da pasta-mãe, prefixo da subpasta]`)

Atenção: a função `subpasta()` procura `prefixo + ' '`. Pastas sem espaço depois do número (ex.: "1.COPY") não casam.

```js
const MOVER_GABI = [
  // Latam dentro do Brasil
  ['1pNPNkeoCM1RCb0555Q2BcDuAz1PJwUMSl6QB3uqwhvE', '1SCgycvKaW2xmpi75uWo7VpuQ0QV3Y3iS', '3.'], // Intercorrências LATAM pesquisa -> Latam / 3. Pesquisa
  // Soltos na raiz de 2. Produtos
  ['1zlO6vme5s8MrtytzWLF7RJnl4TiFTCmVvMrdAB1g-RE', '1CsG9GhSb7NzmP2lCDFxq0frUIGxKqpHT', '8.'], // pesquisa CTX -> CTX / 8. Automação
  ['1ET7jbR3Qy894_rOIsN2pxg6SI4oJAsl-mt7Pt_oUnt0', '1KZMvq-qP5lCxzBldIT1O8Hz2P_1dTvBS', '3.'], // pesquisa Olheiras -> Olheiras / 3. Pesquisa
  ['11r0Gvs8IpbpiOK_EsvkmcBOVL8BGEy-_O7DgARJUelw', '1uJSLzLpOOPVT1VH3LHbNZbN33N1vxRiv', '6.'], // Tags Clint low ticket -> 1. Gestão FEA / 6. Perpétuo
  ['1RmvcfK7Tmn8-x74Hx0uTimWmq1JylerProTUZ1KqCqQ', '1uJSLzLpOOPVT1VH3LHbNZbN33N1vxRiv', '6.'], // Checklist listboss atualizado
  ['1QnFP4Xlcp3hbxkQZC85aXmxbh_K-GhhEjBY50HxKdC8', '1uJSLzLpOOPVT1VH3LHbNZbN33N1vxRiv', '6.'], // Checklist listboss ANTIGA
  // CTX Brasil
  ['1MesaAjscqx9UbYfQUbMLaRaTeosxZspR', '1CsG9GhSb7NzmP2lCDFxq0frUIGxKqpHT', '6.'], // PDF design vendas B -> 6. ID VISUAL
  ['1Gj3YDvRo5HSoOs-KW66JexdK8Y_WsJdO', '1CsG9GhSb7NzmP2lCDFxq0frUIGxKqpHT', '3.'], // Briefing CTX.docx -> 3. Copy
  // Intercorrências Latam
  ['16h6k9gBh1mltf1U7q8w2myqsC-U3X8QVmE93WI5S_dI', '1SCgycvKaW2xmpi75uWo7VpuQ0QV3Y3iS', '1.'], // textos para adaptar -> 1. Copy
  // Master Bio 12/26
  ['1e42SLCx9I_tqPmIeNS2Fsc3SWee7VKeI', '1u5maLF5UoGRjbDxkQqp-NxYf0bsBnV4N', '3.'], // Painel pesquisa PDF -> 3. PESQUISA
  ['1lsgPcNezEjVYWmXg2UbqueTAqWf5fT_LLtobxFTAJlY', '1u5maLF5UoGRjbDxkQqp-NxYf0bsBnV4N', '3.'], // Tabelas pesquisa -> 3. PESQUISA
  // 2026
  ['1ptHXMUT9SQvIlBEFhSev4LmtcFX_Js6j', '18ZDI9-zJwkiO7eCPyjJ-Og6gv5hLCFYH', '5.'], // Análise FEP 2.0 x BFV26 -> 5. BLACK FRIDAY 10/26
  // Elite Mentoring
  ['1GfrGojli8fRRY_M9u8m4abaX4hnUpZOK', '1uNNplZqj2ejN5tHfzd8uCC-tta-Wqmwd', '0.'], // escopo Sessão Estratégica PDF -> PERPÉTUO / 0. PLANEJAMENTO
  // Elite Experience 12/26 (planilhas: só com ok da gestão)
  ['121Ev2d1eN-0cAJmyajbKkxRZQ62mMs-1ff1fLA6sHdE', '19EcKlX3rmF4L-l-DHU4sjb7B4hq_caaW', '11.'], // Aplicações
  ['1G1rbAN1uwtmAxyYS5pNDsC8KKFaozfPI747tBEW9-Gk', '19EcKlX3rmF4L-l-DHU4sjb7B4hq_caaW', '11.'], // Controle de Ingressos
  ['18O4d0lAw0YrFzucsaLK66ZZAwWiLxOZQtMlx8uHocAQ', '19EcKlX3rmF4L-l-DHU4sjb7B4hq_caaW', 'Manual'], // Cópia de Copie Manual do aluno -> Manual do Aluno
  // Webinário Gravado FEB Latam
  ['1rDRo9A7e_5765jGZawo00okB1gCw7bJR', '1PCzXI1aflKnAquekTVjP2TJWo8GgXvx1', '15'], // Plano de disparos LATAM .xlsx -> 15 . AUTOMAÇÃO
  ['1vrP_LZd8V-8koiB2tZJBB85kZ8hwS7lmlI-9MiNvsuA', '1PCzXI1aflKnAquekTVjP2TJWo8GgXvx1', '15'], // Doc para captação - Automação
  ['1Su0tymgxTS0BDqpgMvPjMLmDDJSqf4B7', '1PCzXI1aflKnAquekTVjP2TJWo8GgXvx1', '16.'], // chat-de-comentario.xlsx -> 16. HOTWEBINAR
  ['1TI6SGP_X_VOw5XaIdLKp-ZZtaLSiK1_CcSqGhdCJasU', '1PCzXI1aflKnAquekTVjP2TJWo8GgXvx1', '8.'], // Demandas LATAM -> 8. OPERAÇÃO
  ['1DJ-eZPXZ59rc572OQrV42l7guh4tFkB7', '1PCzXI1aflKnAquekTVjP2TJWo8GgXvx1', '14.'], // pasta Perpétuo FEB-2026...-001 -> 14. REFERÊNCIAS
  ['1H01AGQiSQ3ttQDu38C04W1DI7aKZ14V1', '1PCzXI1aflKnAquekTVjP2TJWo8GgXvx1', '14.'], // pasta Webinário-2026...-001 -> 14. REFERÊNCIAS
  // 1. Gestão FEA
  ['1XUhXZx2_F1s3FrnxWbIf8jiL1F6jEQGW', '1uJSLzLpOOPVT1VH3LHbNZbN33N1vxRiv', '1.'], // Equipe . FEA.xlsx -> 1. Gestão
  // Raiz do Drive compartilhado
  ['1V2fw5Zl8JQr-TJ-SiBGxGda3bb7vupyo', '1ztwjgguHK3VdDHG-j2E5CL4ViGglwpv-', 'Elite Injectors'], // Termo de Comparecimento.docx -> 2. Produtos / Elite Injectors Congress
];
```

Para mover uma pasta (não arquivo) o script precisa de `DriveApp.getFolderById(id).moveTo(destino)`; as duas pastas do Webinário são pastas.

## 9. O que eu (conector) consigo mover sozinha

Dentro do Drive compartilhado: 3 PDFs de dash (Master Bio), 2 docs + 1 pasta do vídeo IA (Elite Experience), pasta de prints e doc do mapa (Elite Mentoring), inventário QR (Intercorrências Latam) e 13 arquivos da raiz de 1. Gestão FEA (destinos na seção 5). Do Meu Drive para o Drive compartilhado: 22 itens da seção 6 (pode ser recusado pelo Drive).

---

## Top 10 prioridades

1. **Tirar o client_secret .json do Drive** (Ebook - Intercorrências BR): credencial exposta.
2. **Trazer para o Drive compartilhado os 22 arquivos da Íris presos no Meu Drive**, começando pelos 5 dossiês v2 do comercial (só a cobrança v2 está em 4. Comercial) e o relatório de pagamentos (LGPD, para Mapeamento de gestão).
3. **MPL 01/27: página de obrigado/pesquisa registrada nos Links úteis dá 404**, a 4 semanas da captação.
4. **Latam misturado no Brasil**: pesquisa do Ebook Intercorrências LATAM dentro de 6. Automação do Brasil.
5. **PLX Brasil sem aba no "Links úteis | Perpétuo"** (aba "CLX - Labial" vazia, com rótulos do CTX) e planilha própria paralela.
6. **Olheiras Brasil: página de vendas registrada (pto-a) diferente da que os links de bio e ManyChat entregam (pto-h)**: confirmar qual vale e registrar.
7. **Desafio Full Face 02/27 e MPL 01/27 sem aba CPL**, Desafio com GERAL e WEB DESIGNER vazios sem "(a criar: responsável, prazo)"; nenhum lançamento tem a aba "Enviar ao Luca".
8. **Briefing duplicado (.docx antigo + Doc vivo) em MTB, MPL e Desafio**: marcar o .docx como antigo.
9. **Arquivos soltos na raiz de 2. Produtos, 1. Gestão FEA, 2026, Master Bio, Elite Experience, Elite Mentoring e Webinário FEB Latam** (rodar a lista do script e meus movimentos).
10. **Padronizar nomes**: pastas BR sem "Brasil", Latam sem "Latam" (Ebook Intercorrências), numeração quebrada (PLX, CTX, 2026, Elite Experience com 13. e 14. VÍDEOS) e nomes das planilhas de Links úteis.

---

## Correções feitas em 19/12

Nada foi apagado, renomeado nem teve permissão alterada. CPX, `client_secret_*.json`, `FEA-Acessos (organizado)` e PLX Brasil não foram tocados.

### Drive · movidos dentro do Drive compartilhado (24)

| Arquivo | Destino |
|---|---|
| FEA · CS e Suporte · Avaliação do robô do Digisac · 18/12 | 1. Gestão FEA / 5. Suporte + CS |
| FEA · CS e Suporte · Robô do Digisac + agentes · 18/12 | 1. Gestão FEA / 5. Suporte + CS |
| FEA-analise-cs-suporte-digisac-2026-12-16 | 1. Gestão FEA / 5. Suporte + CS |
| FEA · Guia de estilo do André para páginas novas | 1. Gestão FEA / 17- Webdesigner |
| FEA · Processo de criação de páginas (esteira) | 1. Gestão FEA / 17- Webdesigner |
| FEA-PR49-MTB-0127-zoom-1440.png e -390.png | 1. Gestão FEA / 17- Webdesigner |
| FEA-PR48-MPL-0127-zoom-1440.png e -390.png | 1. Gestão FEA / 17- Webdesigner |
| FEA · Análise das pesquisas de obrigado · Low tickets Brasil · 17/12 | 1. Gestão FEA / 6. Perpétuo |
| FEA - Revisão dos lançamentos de janeiro (MTB e MPL 01/27) · 16/12 | 1. Gestão FEA / 1. Gestão |
| FEA-video-fornecedor-recortado.mp4 | 1. Gestão FEA / 16. Edição de Vídeo |
| 3 PDFs do dash Master Bio (v1, v2, TEMP-v3) | Masterclass Bioestimuladores 12/26 / 0. PLANEJAMENTO (os 3 juntos; escolher a final fica com a gestão) |
| FEA-Roteiro-video-IA-Elite-Experience (para Luca), [SUBSTITUÍDO] Ideias de roteiro, pasta FEA-video-ia-elite-missao (materiais) | Elite Experience 12/26 / 13. VÍDEOS |
| Pasta PRINTS DEPOIMENTOS · Remarketing Diagnóstico (ADS 088) | Elite Mentoring / PERPÉTUO / 4. TRÁFEGO |
| FEA - Mapa da página de diagnóstico · Elite Mentoring · 16/12 | Elite Mentoring / PERPÉTUO / 6. PÁGINA DE VENDAS |

### Drive · trazidos do Meu Drive para o Drive compartilhado (15)

| Arquivo | Destino |
|---|---|
| FEA-relatorio-formas-de-pagamento-2026 (LGPD) | 1. Gestão / Mapeamento de gestão |
| Dossiês v2 de prospecção, engajamento, fechamento, follow-up e retorno, relacionamento (5) | 4. Comercial (raiz do Drive compartilhado) |
| Combo comercial v2 · mensagens validadas na Clint | 4. Comercial |
| FEA · Concierge Elite · Pontos para avaliar (Keila, 03/12) | Elite Experience 12/26 / 0. PLANEJAMENTO |
| Roteiro de palco · Concierge · Luca (Elite) | Elite Experience 12/26 / 0. PLANEJAMENTO |
| FEA - Time parceiro (formulário) | 1. Gestão FEA / 1. Gestão |
| Aulas FEP - nomes e links (Hotmart) e FEP_indice_de_aulas_por_modulo | 2. Produtos / FEP |
| FEA Pesquisa Black Friday 2025 | 2026 / 5. BLACK FRIDAY 10/26 |
| CAPA WPP REABERTURA RELÂMPAGO BFV 11-26 (envio).png, FEA-capa-grupo-reabertura-relampago.png, -v2-black.png | 2026 / 5. BLACK FRIDAY 10/26 / 2. ARTES |

### Drive · recusado ou não movido (fica com a gestão)

| Item | Motivo |
|---|---|
| Pasta `FEA-aulas-caso-clinico-ES-corrigidas` (`1vdlfA3ctpuxRLdb2E3f-7g3GcaHP_et0`) → FEP Latam | Drive recusou ("caller does not have permission"): pasta do Meu Drive não entra no Drive compartilhado pelo conector. Gabi move pela tela |
| Pasta `FEA-banco-imagens` (`15kgdsmeLm5JCtp-aUuE46Nfx1e9vpvO0`) → IMAGENS DR JOÃO | Mesmo motivo. Gabi move pela tela |
| `FEA · Critérios gerais de revisão de copy` (planilha) | Regra "nunca mover planilha sem ok": aguarda ok da gestão para ir a 15. Copy |
| `FEA-Inventario-QR-Livro-Intercorrencias` (planilha) | Planilha e de livro com 221 páginas, provavelmente o livro Brasil: confirmar se é BR ou Latam antes de mover |
| `Dossiê de cobrança v2` (Meu Drive) | Duplicata da cópia que já está em 4. Comercial; não há pasta de arquivo morto definida. Gestão decide |
| `FEA-importados` (planilha) | Conteúdo: lista de alunos importados por curso na área de membros (nomes e e-mails, LGPD). Sugestão: Mapeamento de gestão ou 5. Suporte + CS; gestão decide |
| `FEA-Acessos (organizado)` | Não movido por instrução (Keila decide) |

### Links úteis · correções

| Planilha · aba · linha | Antes | Depois |
|---|---|---|
| Links úteis \| Perpétuo · CTX - Glabela · linha 13 "Listboss Email - CTX" | apontava para LISTBOSS API WhatsApp - CTX | LISTBOSS E-mail - CTX (`118HlHuG...`) |
| idem · linha 14 | nome vazio, com o link do e-mail | "Listboss API - CTX (versão Google Docs)" → LISTBOSS API WhatsApp - CTX (`1qAf6Ytf...`); nenhum link se perdeu |
| idem · linha 28 "Planilha de respostas" | apontava para Criativos para Tráfego - Perpétuo | [JOÃO PITHON] DADOS DE PESQUISA DE LEADS - [PG-OBRIGADO] CTX - Protocolo Glabela -> Clint (`1zlO6vme...`) |
| Links úteis \| Perpétuo · EBOOK OLHEIRAS · linha 23 (nova, embaixo da Página de Vendas) | não existia | "Página de vendas (versão H, destino dos links traqueados)" → https://eb.joaopithon.com.br/ebook-pto-h/ (200) |
| FEA-Links úteis - Ebook Intercorrências Latam · WEB DESIGNER · B2 | "lp.../ebook-intercorrencias-latam/ (ainda não publicada)" | https://lp.joaopithon.com.br/ebook-intercorrencias-latam/ (200) |
| idem · WEB DESIGNER · B3 | ".../gracias/ (ainda não publicada)" | https://lp.joaopithon.com.br/ebook-intercorrencias-latam/gracias/ (200) |
| idem · WEB DESIGNER · B6 "Página de Onboarding" | "pendente" | https://lp.joaopithon.com.br/ebook-intercorrencias-latam/onboarding/ (200; tarefa "Revisão e publicação da página de onboarding" feita pelo André, PR #62) |
| idem · COPY · B8 "Copy da página de onboarding" | "pendente" | [DEZ-26] FEA-ES \| Página de onboarding - eBook Intercurrencias (`1ENs0oT9...`, tarefa de revisão da Adri e do Matheus feita) |
| FEA-Links úteis - Ebook Olheiras LATAM · B23 "Página de Upsell" | "pendente: página de upsell LATAM (André Vivas)" | "... (a criar: André Vivas, depois que a gestão definir o upsell LATAM; prazo a definir pela gestão)". No ClickUp só existe "Definir upsell LATAM (BR usa o CAC)", com a Keila, sem prazo |
| idem · B42 "Páginas de teste" | "pendente: páginas de teste LATAM" | "... (a definir pela gestão: responsável e prazo)". Sem tarefa no ClickUp |

Links testados com curl (cabeçalho de navegador): as 5 páginas respondem 200; os 4 Docs/Sheets respondem 401 sem login (restritos ao Drive, existência conferida pelos metadados).

### Ficou para a gestão
- **Saar · barra dupla:** os links traqueados do Ebook Olheiras Brasil (`/ebook-bio` e `/ebook-manychat`) redirecionam para `eb.joaopithon.com.br/ebook-pto-h//?utm...` (barra dupla). A página abre, mas o ideal é o Saar corrigir o destino para `/ebook-pto-h/`. Confirmar também qual página vale como oficial (pto-a registrada x pto-h que recebe o tráfego).
- PLX Brasil (aba "CLX - Labial" x planilha "Links úteis PLX") e criação de abas (CPL do MPL e do Desafio, "Enviar ao Luca"): não mexidos, decisão da gestão.
- Linhas vazias sem "(a criar: responsável, prazo)": CTX Brasil (Página de Upsell x2, Banner checkout, Criativos), CTX Latam (onboarding, captura x3, Zoom), MPL 01/27 (vários campos de GERAL e WEB DESIGNER), Desafio 02/27 (GERAL e WEB DESIGNER). Não preenchi para não inventar responsável.
- MPL 01/27 · página de obrigado `/preenchimento-labial/pesquisa` continua 404.
