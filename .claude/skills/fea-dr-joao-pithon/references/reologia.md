# Reologia de preenchedores: Reology Map / Reologia MAP (Dr. João Pithon)

Fontes (siglas usadas abaixo):
- **[LAUDO]**: planilha `Reologia_Preenchedores_Pithon_Napoli.xlsx` (Drive 1A2Tlzm822ShV6r5txxQ-pntw6N2WPu3e). Abas: Resumo, Dados Completos, Ranking, ChartData, Gráficos.
- **[MESTRE]**: Documento Mestre do Reology Map (artifact 9e3e1650), consolidado em 25/08/2026.
- **[SOMA]**: artifact "Soma G'+G''" (87546164).
- **[ANALISE]**: artifact "Análise Reológica 76" (e04bf822).
- **[SLIDES]**: artifact "Reologia dos Géis de AH" (9012ea98).
- **[EBOOK]**: eBook "Reologia do Ácido Hialurônico, Guia Reology Map", 1ª edição, ago/2026 (artifact 6b770999), texto extraído.
- **[EBOOK2]**: e-book "Reologia MAP" (artifact 470a24da). É o mais recente, com 129 páginas só de imagem. Só o sumário foi lido; ver Lacunas.
- Para filosofia/reologia básica das aulas (concentração, partícula, BDDE/DVS, olheira com baixo SF), ver `preenchimento/filosofia-e-metodo.md`. Não é repetido aqui.

---

## 1. Metodologia do laudo

| Item | Valor | Fonte |
|---|---|---|
| Solicitante | Clínica Pithon Napoli LTDA | [LAUDO] |
| Executora | BioSmart Nanotechnology Ltda., Incubadora Municipal de Araraquara, Araraquara/SP | [LAUDO] |
| Analista | Andressa Baggio Dias | [LAUDO] |
| Responsável técnico | Dr. Hernane da Silva Barud, CRQ 04168330 | [LAUDO] |
| Data do relatório | 04/08/2026 | [LAUDO], [EBOOK] |
| Equipamento | Reômetro rotacional TA Instruments AR-1500ex | [LAUDO] |
| Temperatura | 25 °C (não 37 °C) | [LAUDO] |
| Geometria | Placas paralelas Ø 20 mm, gap 500 µm | [LAUDO] |
| Amostra | 0,6 mL | [MESTRE] |
| Varredura | Frequência de 10 → 0,01 Hz, 15 pontos por década | [MESTRE] |
| Frequências tabuladas | Anexo 1 = 10 / 5 / 1 Hz; Anexo 2 = 0,7 / 0,1 / 0,01 Hz | [MESTRE] |
| Universo | 76 ensaios, 75 produtos canônicos (Restylane Lido em 2 lotes), 21 marcas, lote identificado por ficha | [LAUDO], [MESTRE], [EBOOK] |
| Classificação da planilha (a 1 Hz) | 3 níveis: "Muito elástico (sustentação)" = 60 produtos; "Moderadamente elástico" = 10; "Predomínio viscoso (fluido)" = 6 | [LAUDO] |

**Não medido** nesta rodada: coesividade quantitativa, Swelling Factor (SF), força de extrusão, Strain X/varredura de amplitude, compressão, duração. Prioridade da 2ª rodada laboratorial. Nas fontes, isso aparece marcado com 💧 / "dado ausente é informação, nunca inferência" [MESTRE], [EBOOK].

**Frequência de referência.** A planilha ranqueia a 1 Hz. O projeto adotou **0,7 Hz** como referência: "0,7 HZ É A NOSSA REFERÊNCIA PADRONIZADA DE COMPARAÇÃO, NÃO UM 'G′ UNIVERSAL'". A recomendação é exibir o par 0,7 Hz (movimento) + 0,01 Hz (repouso) [MESTRE]. Cor, grupo, assinatura e ranking do eBook são todos lidos a 0,7 Hz [EBOOK]. **Lacuna:** nenhuma fonte justifica tecnicamente por que 0,7 Hz e não 1 Hz, além de ser a frequência da faixa "mímica habitual" e do Anexo 2.

---

## 2. Conceitos

- **G′ (módulo elástico/armazenamento, Pa).** É a capacidade de manter a forma sob carga ("maior capacidade de manter forma sob carga"). A 0,7 Hz vai de 33,64 Pa (Belotero Balance) a 935,94 Pa (Restylane Shaype), uma diferença de 28×. Estatísticas a 0,7 Hz: P25 147,9 · mediana 251,7 · P75 352,3 · P90 544,6 [MESTRE].
- **Escala ancorada em produtos:** 40 Pa ≈ Balance/Up Fine · 100 ≈ Skinvive/Ultra XC · 200 ≈ Evofill Ultra Deep · 300 ≈ Stylage XL · 500 ≈ Hyafilia Mold · 700+ ≈ Lyft/Volux/Shaype [MESTRE].
- **G″ (módulo viscoso/perda, Pa).** É a componente dissipativa.
- **tan δ = G″/G′.** "É uma razão, não uma força". Um tan δ alto num gel de G′ baixo não equivale a um tan δ alto num G′ alto [EBOOK]. Componente viscosa relativa alta significa que o gel "acompanha o movimento e se distribui". A 0,7 Hz vai de 0,07 a 0,69, com quartis 0,15 / 0,20 / 0,27 [MESTRE].
- **η\* (viscosidade complexa, Pa·s).** Fica entre ~8,8 e ~205 Pa·s a 0,7 Hz e entre ~164 e ~11.451 Pa·s a 0,01 Hz [MESTRE]. Correlaciona quase linearmente com G′ [SLIDES]. Exemplo do Neauvia Intense: de 10 para 0,01 Hz, o G′ cai 58%, o tan δ se mantém em 0,23 e o η\* aumenta 407× [SLIDES].
- **Frequências = cenários clínicos** [MESTRE]: 10–5 Hz = gestos rápidos; 1–0,7 Hz = mímica habitual; 0,1 Hz = expressões lentas; 0,01 Hz = repouso. Um valor isolado é uma "fotografia"; a varredura é o "filme".
- **Skinvive:** tan δ 1,54 a 0,01 Hz. É o único gel do banco que vira líquido em repouso [MESTRE].
- **Coesividade.** Não medida. Só entra como modificador "verde" quando é declarada pelo fabricante ou pela literatura [MESTRE].
- **Swelling factor (SF).** Não medido. "Swelling do gel ≠ edema clínico"; "baixo G′ ≠ baixo SF" [MESTRE]. Para olheira: "o tamanho da partícula ajuda a explicar; o SF medido é o que confirma" [EBOOK].
- **Concentração / reticulação.** "Concentração ≠ reologia"; "partícula ≠ G′"; "tecnologia ≠ faixa de G′"; "nome comercial ≠ reologia" ("SOFT NÃO É AZUL") [MESTRE]. Exemplo: as linhas com 20 mg/mL variam de 56 a 841 Pa (ver as escadas no §6). Reticulantes citados: BDDE, DVS, EGDE, PEGDGE [EBOOK]. A hialuronidase cliva a ligação β(1→4), com pH ótimo de 5–7 e 37 °C [EBOOK].
- **Strain X / MOCx (dados externos, não do laudo)** [SLIDES], de Zhu, da Silva, Murray & Dreiss (King's College), J Colloid Interface Sci 713 (2026) 140085; 24 fillers; 6,28 rad/s, 37 °C; varredura de amplitude de 0,001% a 1000% (LVR, escoamento, cruzamento):
  - **StrainX** = deformação no cruzamento G′ = G″. Correlação com G′ de −0,45.
  - **MOCx** = coesão em J·m⁻³ (método de Sarkar).
  - Belotero Balance: G′ 45,4; StrainX 1000%; MOCx 51,3. Restylane L: G′ 1008; StrainX 13,8%; MOCx 51,3.
  - Volux recupera 54% após deformação de 500%.
  - Neauvia (concentração, G′, StrainX, MOCx, recuperação): Intense 28 mg/mL, 232, 1281%, 701, 85,3% · LV 26, 313, 1160%, 975, 89,5% · Stimulate 26, 278, 1025%, 924, 87,4% · Intense Rheology 22, 187, 1001%, 3295, 86,4%.
- **Anti-inferências (regras do autor)** [MESTRE]:
  - G′ ≠ coesividade, volumização, lifting ou extrusão;
  - G′ não define plano;
  - "G′ não é segurança vascular";
  - tan δ ≠ fluidez;
  - baixo G′ ≠ baixo SF;
  - swelling ≠ edema.
- **Mesmo G′ ≠ mesmo gel.** Refyne e Rennova Fill Fine Lines têm ambos G′ 81,6 Pa, mas tan δ de 0,29 × 0,53 [EBOOK].

### Soma G′+G″ [SOMA]
Os 76 produtos foram ordenados por G′+G″ a 0,7 Hz. Mínimo 45,94 (Up Fine); máximo 1077,74 (Shaype); média 331,99.

| Faixa | G′+G″ (Pa) | Leitura |
|---|---|---|
| Mínima | 45–100 | máxima integração |
| Baixa | 110–180 | integração + movimento |
| Moderada | 200–350 | equilíbrio |
| Alta | 370–500 | estrutura forte |
| Muito alta | 520–1077 | máxima estrutura |

Por cor: azul 34 produtos (média 168,43), amarelo 15 (306,97), roxo 27 (551,86).

[ANALISE] traz um radar com uma "SOMA" de G′+G″+tan δ+η\*. **Lacuna:** não há justificativa física para somar grandezas de unidades diferentes.

---

## 3. A classificação do Dr. João (o "mapa")

Lema: **"A COR CLASSIFICA. O NÚMERO POSICIONA."** [MESTRE]

### Camada A: 5 classes de necessidade clínica (cor = necessidade da região) [MESTRE]
| Classe | Cor | Regiões |
|---|---|---|
| Baixo G′ | azul | fronte, glabela, têmporas, supercílio |
| Alto G′ | preto | nariz, mento, mandíbula, arco zigomático |
| Baixo SF | amarelo | olheiras |
| Alto tan δ | vermelho | lábios e perioral |
| Alta coesividade + volumização | verde | sulco nasolabial, labiomentoniano, crown lifting, bochecha |

### Camada C: cor-base do produto (pelo G′ a 0,7 Hz) [MESTRE], [EBOOK]
| Cor | G′ 0,7 Hz | Verbo |
|---|---|---|
| Azul | < 200 Pa | INTEGRA |
| Amarelo | 200–299,99 Pa ("a cor do vale") | PREENCHE |
| Roxo | ≥ 300 Pa | SUSTENTA / PROJETA |

Modificadores:
- **rosa** = tan δ ≳ 0,26 (de 0,15 a 0,21 não recebe rosa);
- **verde** = maleabilidade/coesividade, só quando declarada;
- **água/laranja** = SF não medido.

Critério de "equilibrado": G′ ≥ 200 e tan δ ≥ 0,21. No banco completo isso dá 10 ensaios: Neauvia Stimulate, Singderm, Restylane Lido (22647), Belotero Volume+, Neauvia Intense, e.p.t.q S300, Up Max, Restylane Lido (27003), Restylane Skinbooster e Hyafilia S Plus. Versões antigas listavam 7 [EBOOK].

Faixas de outros parâmetros a 0,7 Hz:
- [ANALISE]: G″ < 50 / 50–150 / ≥ 150; tan δ roxo ≤ 0,15, amarelo 0,15–0,20, azul > 0,20; η\* < 50 / 50–150 / ≥ 150 Pa·s.
- [SLIDES]: G″ e η\* com cortes em 50/100. tan δ até 0,15 = elástico, 0,15–0,20 = maleável, > 0,20 = dinâmico.

Tarefas geométricas [MESTRE]: LINHA (azul), VALE (amarelo), CURVA (amarelo/roxo), SUPORTE (roxo), VÉRTICE (roxo).

### Camada B: grupos/fenótipos (iterações sucessivas)
**Iteração 1, 5 grupos visuais** [MESTRE]:

| Grupo | Produtos | % |
|---|---|---|
| azul+rosa | 28 | 36,8% |
| azul+amarelo+rosa | 6 | 7,9% |
| amarelo | 14 | 18,4% |
| roxo completo | 2 (Hyafilia V e Shaype) | 2,6% |
| roxo+modificador | 26 | 34,2% |

Progressão: INTEGRA → INTEGRA+DÁ CORPO → PREENCHE → MODELA/SUSTENTA/VOLUMIZA → PROJETA.

**Iteração 2, 4 fenótipos** [MESTRE]:
- Integrativo dinâmico, 34 (ESPALHA+ACOMPANHA);
- Preenchedor, 14 (PREENCHE);
- Estrutural, 18 (SUSTENTA/PROJETA; Restylane Defyne entra aqui);
- Estrutural maleável, 10 (SUSTENTA+MOLDA).

Os rótulos dos rankings do eBook usam ainda: INTEGRATIVO DINÂMICO, PROJETA, ESTRUTURAL DINÂMICO, ESTRUTURAL MALEÁVEL.

**Versão do eBook: 3 famílias, 9 assinaturas, 6 grupos** [EBOOK]. Famílias: azul 34, amarela 14, roxa 28.

| Grupo | Nome no [EBOOK] | Cor | Faixas | Nº / G′ 0,7 Hz | Contexto / exemplo |
|---|---|---|---|---|---|
| G1 | Integrativo dinâmico (P1) | azul+rosa | G′ 0–200; G″ geralmente 0–50; tan δ > 0,20; η\* baixo | 28; 33,64–183,33 | correções suaves, áreas dinâmicas, lábio natural; ex.: Belotero Balance |
| G2 | Integrativo volumizador (P2) | azul+amarelo+rosa | G′ 0–200; G″ 50–100; tan δ > 0,20 | 6; 102,26–199,67 | lábios com mais volume, regiões dinâmicas com corpo, sulcos suaves; ex.: Belotero Intense |
| G3 | Preenchedor intermediário (P3) | amarelo | G′ 200–300; G″ ≈ 50–100; tan δ ≈ 0,15–0,20; η\* intermediário | 14; 221,87–285,83 | volume moderado, sulcos e transições; ex.: Belotero Volume |
| G4 | Estrutural intenso (P4) | roxo completo | G′ > 300 (aqui > 800); G″ > 100; tan δ 0–0,15; η\* > 100 | 2; 840,54–935,94 | mento, mandíbula, arco zigomático, vértices (nariz "apenas racional, risco vascular"); ex.: Shaype |
| G5 | Estrutural modulado (P5) | roxo + azul/amarelo/verde | G′ > 300; G″ 0–100; tan δ 0,07–0,20; η\* intermediário a alto | 26; 292,62–800,09 | mandíbula/mento com corpo, têmporas, bochecha, contorno; ex.: Biogelis Volumax |
| G6 | Precisos, baixo SF (transversal, 💧) | roxo, uso na olheira | alto G′ + AH 20–22 mg/mL + partícula grande + maior estabilidade química | 5 citados | olheira: Yvoire Contour+ (G′ 579,90, tan δ 0,10, "1ª escolha", plano subcutâneo superficial); Perfectha Subskin (343,00, 0,15); Lyft (718,22, 0,18); Voluma (362,97, 0,09); UP Contour (328,48, 0,15) |

- Nomes alternativos no sumário de [EBOOK2]/versão anterior: G1 "Fluidos Dinâmicos", G2 "Fluidos com corpo", G3 "Equilibrados", G4 "Projetores Puros", G5 "Estruturais Moldáveis", G6 "Precisos".
- Textura visual: gota (G1–2), mel (G3), rígido/fraturado (G4–5).
- **Lacuna:** a lista das 9 assinaturas não foi extraída.
- G6: "sem SF confiável, não existe 'ranking definitivo' para olheiras" [EBOOK].

Três usos do alto G′: projeção, volumização e olheira [EBOOK]. "O gel é escolhido para a tarefa, não para a região" [EBOOK].

### Camadas de evidência [EBOOK]
1. **Medido:** laudo, a 0,7 Hz. É a única camada que gera cor, grupo e ranking.
2. **Fabricante (\*):** nunca comparado lado a lado com a camada 1.
3. **Literatura.**
4. **Interpretação** do autor.

Mais o "dado ausente" (💧). Regra: "comparabilidade é interna ao protocolo". Números de fontes diferentes nunca entram na mesma tabela.

---

## 4. Escolha do produto por região (segundo o autor)

Sequência decisória: **ANATOMIA → DEFEITO → OBJETIVO → PLANO → PRODUTO → (DISTRIBUIÇÃO) → VOLUME → TÉCNICA**. "RESULTADO = PRODUTO × VOLUME × PLANO × TÉCNICA × TECIDO" [MESTRE].

Regiões por família [EBOOK]:
- **azul:** oral/perioral, lábio, têmpora, fronte, supercílio, sulco nasolabial, labiomentual;
- **amarela:** labiomentual, nasolabial, pré-jowl, bochecha, auricular anterior, valorização de mandíbula;
- **roxa:** mento, nariz, arco zigomático, mandíbula, têmpora (crown lift), olheira.

Guia rápido [EBOOK cap. 17 = MESTRE §8]:

| Região | Necessidade | Produtos (1ª escolha / fortes) | Observação |
|---|---|---|---|
| Fronte / glabela / supercílio | azul, baixo relevo | Neuramis Lido · Restylane Refyne · Biogelis Fine Lines · UP Fine | Glabela: alerta vascular máximo; "reologia não é segurança" |
| Têmporas | azul/amarelo + coesividade | Belotero Volume+ (1ª) · Refyne (fanning) · Volyme · Voluma · Stylage XL | SF/coesividade sempre exigidos |
| Olheiras | amarelo, baixo SF | Yvoire Contour+ (1ª) · Perfectha Subskin (1ª) · Lyft · Voluma · UP Contour ([MESTRE] inclui também Rennova Fill Eyes Lines) | "Nunca escolher pelo G′"; ~20 mg/mL; SF não medido |
| Lábios, dinâmica | vermelho, alto tan δ | Kysse · Neuramis Deep · Kiss · S100 · Belotero Intense · Stylage (Special) Lips · Evofill Derm · Ultra XC | Não existe "a reologia do lábio": 4 tarefas (integração, corpo, contorno, arquitetura). Banco labial com tan δ de 0,14 a 0,39 |
| Lábios, estrutura | roxo, seletivo | Rennova Lips Plus · Volbella | "Filler labial pode ser azul ou roxo" |
| Sulco nasolabial | verde, vale + coesividade | Biogelis Volume · Deep Line · Rennova Lift · Stylage L · Cutegel CL-Max · Sofiderm Derm · Defyne ([MESTRE] + Singderm, S300) | Alternativa: tratar o suporte adjacente (terço médio) |
| Marionete / labiomentoniano | amarelo/verde | S300 · Saypha Filler · Singderm · Deep Line · Fill · Outline+ · Milimetric Mod./Int. | |
| Malar / bochecha (difuso) | verde, curva | Volyme · Voluma · Belotero Volume+ · Biogelis Volume · Saypha Volume · UP Max · Sofiderm Deep · Stylage XL | Convexidade ≠ vértice |
| Zigoma (projeção focal) | roxo, vértice | Lyft (1ª) · Volumax · S500 · Neuramis Volume · Saypha V Plus · UP Contour · Yvoire Volume+ · Volux · Hyafilia V | Ponto de luz: pequenos volumes |
| Mento | roxo, corpo × vértice | Vértice: Volux · Shaype · Lift Plus · Saypha V Plus · Hyafilia V · Lyft. Corpo: Ultra Volume · Sofiderm Deep · Stylage XL · Hyafilia Mold | "MOLD modela; VOLUME projeta" |
| Mandíbula / ângulo | roxo, linha + vértice | Lyft · Volux (1ª) · Lift Plus · UP Contour · Hyafilia V/Mold · Stylage XL | |
| Pré-jowl | vale × linha | Preencher: Deep Line · Fill · Sofiderm Derm. Construir: Lift Plus · Volux · UP Contour | Mesma região, duas tarefas |
| Fossa piriforme | roxo, suporte profundo | Volumax · S500 · Neuramis Volume · Saypha Volume/Plus · Sofiderm Deep · Hyafilia Mold | Alerta vascular |
| Nariz | roxo, projeção | Racional: Volux · Shaype · Lift Plus · S500. NUNCA 1ª escolha automática | "G′ não é segurança vascular" |
| Qualidade de pele | integrar | Skinvive (microdepósitos intradérmicos) | "A terceira função do AH: tratar o tecido" |
| Corporal | adaptação × estrutura | Sofiderm Derm Plus (precisão) × Sub-Skin (estrutura) | "Não existe uma única reologia do preenchedor corporal" |

Mapa Reológico Facial do livro, em setas (G′ / coesividade / tan δ / SF / integração) [MESTRE]:

| Região | G′ | Coesividade | tan δ | SF | Integração |
|---|---|---|---|---|---|
| Olheira | ↓ | ↓ | ↑ | ↓↓↓ | ↑↑↑ |
| Lábio | ↓ | média | ↑↑ | ↓ | ↑↑ |
| Nariz | ↑↑↑ | ↑↑↑ | ↓ | ↓ | média |
| Zigoma | ↑↑ | ↑↑ | ↓ | ↓ | média |
| Mandíbula | ↑↑↑ | ↑↑ | ↓ | ↓ | baixa |
| Têmpora | média | alta | média | ↓ | alta |
| Mento | ↑↑↑ | ↑↑ | ↓ | ↓ | média |

(Contradição com o G6 e com a regra "olheira = G′ alto + baixo SF": ver o §8.)

---

## 5. Tabela compacta dos 76 ensaios (laudo, valores a 1 Hz + η\* a 0,01 Hz)

Classe = classificação da planilha: **MES** Muito elástico (sustentação) · **ME** Moderadamente elástico · **PV** Predomínio viscoso (fluido). G′ em Pa; η\* em Pa·s. Os valores de 0,7 Hz citados no texto vêm do [EBOOK]/[MESTRE].

| Produto | G′ 1 Hz | tan δ 1 Hz | η\* 0,01 Hz | Classe |
|---|---|---|---|---|
| Belotero Balance | 37,64 | 0,70 | 163,61 | PV |
| Belotero Intense | 197,15 | 0,33 | 1614,77 | ME |
| Belotero Volume+ | 262,95 | 0,23 | 2454,16 | MES |
| Biogelis Fine lines | 183,41 | 0,20 | 1535,85 | MES |
| Biogelis Global | 183,62 | 0,19 | 1682,60 | MES |
| Biogelis Volumax | 398,82 | 0,18 | 3710,29 | MES |
| Biogelis Volume | 260,16 | 0,20 | 2587,85 | MES |
| Cutegel CL-Max | 289,31 | 0,20 | 3267,79 | MES |
| e.p.t.q S100 | 77,62 | 0,56 | 388,85 | PV |
| e.p.t.q S300 | 235,90 | 0,24 | 2303,34 | MES |
| e.p.t.q S500 | 367,01 | 0,19 | 3847,20 | MES |
| Evofill Derm | 173,08 | 0,36 | 1372,18 | ME |
| Evofill Ultra Deep | 209,59 | 0,29 | 2007,83 | MES |
| Finahfil Intense | 345,49 | 0,11 | 4116,16 | MES |
| Hyafilia M Plus | 539,16 | 0,16 | 5543,06 | MES |
| Hyafilia S Plus | 294,23 | 0,20 | 2351,56 | MES |
| Hyafilia V Plus | 856,04 | 0,15 | 10760,40 | MES |
| Juvéderm Skinvive | 109,56 | 0,51 | 492,73 | PV |
| Juvéderm Ultra Plus XC | 167,64 | 0,25 | 1919,50 | MES |
| Juvéderm Ultra XC | 117,63 | 0,35 | 1107,60 | ME |
| Juvéderm Volbella | 258,76 | 0,15 | 2741,84 | MES |
| Juvéderm Volift | 367,32 | 0,09 | 4362,24 | MES |
| Juvéderm Voluma | 367,32 | 0,09 | 4362,24 | MES |
| Juvéderm Volux | 676,30 | 0,07 | 8419,93 | MES |
| Milimetric PRO Intenso | 178,54 | 0,28 | 1688,89 | MES |
| Milimetric PRO Leve | 61,98 | 0,58 | 289,34 | PV |
| Milimetric PRO Moderado | 78,95 | 0,49 | 487,43 | ME |
| Neauvia Intense | 260,65 | 0,23 | 2423,16 | MES |
| Neauvia Stimulate | 295,41 | 0,28 | 2409,66 | MES |
| Neuramis Deep | 172,49 | 0,27 | 1280,30 | MES |
| Neuramis Lido | 96,02 | 0,38 | 465,29 | ME |
| Neuramis Volume | 322,87 | 0,15 | 3423,99 | MES |
| Perfectha Deep | 394,88 | 0,12 | 4857,06 | MES |
| Perfectha Derm | 449,31 | 0,11 | 5314,56 | MES |
| Perfectha Subskin | 351,30 | 0,15 | 4195,61 | MES |
| Rennova Deep Line | 188,78 | 0,18 | 1953,67 | MES |
| Rennova Fill | 125,81 | 0,35 | 1072,88 | ME |
| Rennova Fill Eyes Lines | 95,68 | 0,53 | 536,60 | PV |
| Rennova Fill Fine Lines | 89,35 | 0,54 | 492,61 | PV |
| Rennova Lift | 257,86 | 0,12 | 3505,38 | MES |
| Rennova Lift Plus | 481,87 | 0,07 | 6428,69 | MES |
| Rennova Lips Plus | 416,46 | 0,18 | 4480,23 | MES |
| Rennova Ultra Volume | 227,59 | 0,14 | 2409,21 | MES |
| Restylane Defyne | 296,53 | 0,09 | 3820,83 | MES |
| Restylane Kysse | 182,94 | 0,15 | 2204,16 | MES |
| Restylane Lido lote 22647 | 643,88 | 0,26 | 5724,34 | MES |
| Restylane Lido lote 27003 | 835,48 | 0,25 | 6899,01 | MES |
| Restylane Lyft | 735,66 | 0,18 | 8581,51 | MES |
| Restylane Refyne | 85,65 | 0,31 | 842,93 | ME |
| Restylane Shaype | 961,47 | 0,15 | 11450,70 | MES |
| Restylane Skinbooster | 588,77 | 0,26 | 4583,27 | MES |
| Restylane Volyme | 141,50 | 0,18 | 1732,26 | MES |
| Revanesse Contour+ | 149,56 | 0,28 | 1213,71 | MES |
| Revanesse Kiss | 140,33 | 0,39 | 1051,80 | ME |
| Revanesse Outline+ | 153,89 | 0,23 | 1480,91 | MES |
| Revanesse Shape+ | 177,98 | 0,19 | 2037,08 | MES |
| Revanesse Ultra+ | 135,13 | 0,31 | 1071,66 | ME |
| Saypha Filler | 148,34 | 0,25 | 1704,18 | MES |
| Saypha Volume | 256,43 | 0,12 | 3384,34 | MES |
| Saypha Volume Plus | 494,62 | 0,07 | 6515,04 | MES |
| Singderm | 300,79 | 0,28 | 2501,97 | MES |
| Sofiderm Deep | 230,49 | 0,19 | 2252,03 | MES |
| Sofiderm Derm | 152,04 | 0,22 | 1558,85 | MES |
| Sofiderm Derm Plus | 127,24 | 0,25 | 1115,49 | MES |
| Sofiderm Derm Sub-Skin | 337,96 | 0,14 | 3506,95 | MES |
| Sofiderm Fine Lines | 158,52 | 0,25 | 1518,36 | MES |
| Stylage L | 267,48 | 0,17 | 3213,07 | MES |
| Stylage Lips | 173,25 | 0,21 | 1624,54 | MES |
| Stylage XL | 312,73 | 0,16 | 3881,46 | MES |
| Up Contour | 337,05 | 0,14 | 3427,68 | MES |
| Up Deep | 183,56 | 0,19 | 1876,13 | MES |
| Up Fine | 37,92 | 0,41 | 290,65 | ME |
| Up Max | 371,02 | 0,22 | 4320,42 | MES |
| Yvoire Classic+ | 326,43 | 0,14 | 3707,97 | MES |
| Yvoire Contour+ | 588,29 | 0,11 | 7503,12 | MES |
| Yvoire Volume+ (lote N/D) | 365,96 | 0,16 | 4519,28 | MES |

Destaques do Resumo da planilha (1 Hz):
- **Maior G′:** Shaype 961,47 · Hyafilia V 856,04 · Restylane Lido 27003 835,48 · Lyft 735,66 · Volux 676,30.
- **Menor tan δ:** Volux, Rennova Lift Plus e Saypha V Plus com 0,07; Volift e Voluma com 0,09.
- **Maior tan δ:** Balance 0,70 · Milimetric Leve 0,58 · S100 0,56 · Fill Fine Lines 0,54 · Fill Eyes Lines 0,53.
- **Maior η\* a 0,01 Hz:** Shaype 11.450,70 · Hyafilia V 10.760,40 · Lyft 8.581,51 · Volux 8.419,93 · Yvoire Contour+ 7.503,12.

Rankings a 0,7 Hz [EBOOK cap. 15]:
- **Top 10 G′:** Shaype 935,94 · Hyafilia V 840,54 · Restylane 27003 800,09 · Lyft 718,22 · Volux 669,12 · Restylane 22647 617,71 · Yvoire Contour+ 579,90 · Skinbooster 562,82 · Hyafilia M 526,31 · Saypha V Plus 488,91.
- **10 menores G′:** Balance 33,64 · Up Fine 33,66 · Milimetric Leve 56,26 · S100 70,35 · Milimetric Moderado 72,44 · Fill Fine Lines 81,53 · Refyne 81,57 · Fill Eyes Lines 87,38 · Neuramis 89,70 · Skinvive 102,26.
- **Alto G′ (≥ 300) com maior tan δ:** Restylane 22647 e 27003 e Skinbooster (0,26) · Up Max (0,21) · Volumax e S500 (0,19) · Lips Plus e Lyft (0,18) · Hyafilia M e Yvoire Volume+ (0,16).

---

## 6. Escadas, pares e "nome comercial não é reologia"

**Escadas por linha (G′ 0,7 Hz, todos a 20 mg/mL)** [MESTRE]:
- Milimetric 56 → 72 → 170
- e.p.t.q 70 → 226 → 355
- Saypha 143 → 252 → 489
- Stylage 167 → 260 → 305
- Hyafilia 284 → 526 → 841

Outros pontos [MESTRE]:
- Sofiderm Derm Plus tem partícula de 1500 µm e o menor G′ da linha (122).
- O G′ dos produtos chamados "fine lines" varia 5×.

**Caso Perfectha** [EBOOK]: a escada comercial é Finelines → Derm → Deep → Subskin, mas o G′ medido sai invertido: Derm 440,68 > Deep 386,46 > Subskin 343,00. O Subskin pode ser melhor por coesividade/bolus, propriedades não medidas.

**Pares quase idênticos** [MESTRE]:
- Rennova Lift Plus ≈ Saypha V Plus
- Sofiderm Derm ≈ Revanesse Outline+
- Rennova Fill ≈ Ultra XC
- Milimetric Intenso ≈ Neuramis Deep
- Milimetric Moderado ≈ S100
- Hyafilia Soft ≈ Cutegel CL-Max

**Reconciliação de nomes** [EBOOK]:
- Yvoire Classic/Volume/Contour = geração "+"
- Volite = Skinvive
- Milimetric Fino/Moderado/Profundo = PRO Leve/Moderado/Intenso
- EVO = Evofill
- Finafill = Finahfil Intense
- Belotero Soft, Perlane e Rennova Ultradeep não estão no banco.

---

## 7. Anomalias do laudo (auditoria [MESTRE] §6 + errata [EBOOK])

1. **Volift e Voluma idênticos** em todas as 6 frequências (lotes 1003113042 e 1003471713). Provável duplicação.
2. **Belotero Volume+ = Neauvia Intense** a 0,7 Hz (252,61 / 57,31 / 0,23). A 5 Hz, o G′ também é igual (330,60).
3. **Neauvia Stimulate = Singderm** a 0,7 Hz e a 5 Hz (285,83 / 78,16 / 0,27).
4. Perfectha Subskin a 0,7 Hz: tan δ impresso 0,20; calculado 0,152 (52,00/343,00). Corrigido para 0,15 na errata.
5. Restylane Lido 22647 a 10 Hz: tan δ impresso 0,30; calculado 0,253.
6. η\* de Belotero Intense e Volume+ a 1 Hz trocados entre si (42,96 ↔ 33,09).
7. η\* a 5 Hz: Neuramis Lido 16,36 (esperado ~4,73); Restylane Volyme 22,87 (esperado ~5,61; é o valor de 1 Hz duplicado).
8. Up Fine, Up Deep e Up Max a 0,7 Hz: η\* ~29% acima do esperado (fator ~1,293).
9. Lote do Skinvive gravado como "1,00309E+11" (corrompido pelo Excel).
10. Rennova Fill e Fill Eyes Lines com o mesmo lote YLA25503.
11. Yvoire Volume+ sem lote ("N/D") e ausente da Tabela 1 do laudo.
12. Dois lotes de Restylane Lido com ~30% de diferença (617,71 × 800,09 Pa a 0,7 Hz). Variabilidade lote a lote.
13. Fichas × tabela: Balance 0,37 × 0,69; Kysse e Yvoire Classic+ pegaram valores de 10 Hz; Biogelis Global 166,98 e Yvoire Volume+ 524,61 não batem com nenhuma frequência.
14. Errata [EBOOK]:
    - S500, tan δ 0,23 → 0,19 (67,30/355,13);
    - Subskin, tan δ 0,20 → 0,15;
    - Saypha Filler, G″ 39,36 → 33,52 Pa (39,36 é do Revanesse Ultra+).
    - Os rankings antigos foram feitos sobre 42 produtos. A tabela-mestra conferiu em 39 de 42.

**Laudo × literatura/fabricante** (protocolos diferentes; o autor não os mistura) [EBOOK], [MESTRE]:
- Belotero: Balance 33,64 × 128 (lit.); Intense 186,11 × 255; Volume+ 252,61 × 438.
- e.p.t.q (fabricante, Anton Paar MCR302, placa 25 mm, gap 1.000 µm, 0,1 Hz): S100 70,35 × 36; S300 226,00 × 144; S500 355,13 × 232. Em tan δ, S100 0,56 × 0,46.
- Yvoire, estudo de linha: Classic+ 319,88 × 286 (tan δ 0,14 × 0,36); Volume+ 358,50 × 253 (0,16 × 0,29); Contour+ 579,90 × 484 (0,10 × 0,32). O mesmo estudo traz partícula de 693 ± 344 a 1.258 ± 742 e força de injeção de 9,8 a 19 N.
- Concordância: S300 a 0,1 Hz, 172,87 × 174,18.
- Divergências: Cutegel 701 × 282; S100 tan δ 0,50 × 0,22 [MESTRE].

---

## 8. Contradições entre fontes e lacunas

- **Olheira:** a Camada A põe olheira no amarelo/baixo SF, e o Mapa Reológico Facial dá G′↓. Mas o G6 do eBook e as aulas usam G′ alto (Yvoire Contour+ 580 Pa, Lyft 718 Pa) com baixo SF. A regra estável é "nunca escolher pelo G′; baixo SF + ~20 mg/mL + partícula grande".
- **Contagens por cor:** 34/14/28 no [EBOOK]/[MESTRE] (Defyne no roxo/estrutural) × 34/15/27 no [SLIDES]/[SOMA] (corte estrito < 300 Pa).
- **Faixas de G″/η\*:** 50/100 no [SLIDES] × 50/150 no [ANALISE].
- **G′ citado nas aulas × laudo:** Yvoire Contour ~484 e Lyft ~411 (aulas/e-book antigo; o 484 é da literatura da geração anterior) × laudo 579,90 e 718,22 a 0,7 Hz (588,29 e 735,66 a 1 Hz).
- **Voluma:** as aulas dizem "G′ muito alto" × laudo 362,97 Pa a 0,7 Hz (367,32 a 1 Hz), idêntico ao Volift (suspeita de duplicação).
- **Universo:** [EBOOK2] fala em "87 ensaios" (cap. 14, "Rankings completos, os 87 ensaios lado a lado") × 76 no laudo e no [EBOOK]. Não verificado: [EBOOK2] é só imagem. Pode indicar uma 2ª rodada com 11 ensaios a mais.
- **Lacunas:**
  - SF, coesividade, extrusão e Strain X não foram medidos no laudo;
  - faltam a lista das 9 assinaturas e o texto integral de [EBOOK2];
  - não há justificativa formal para 0,7 Hz em vez de 1 Hz;
  - a temperatura do ensaio é 25 °C, não a fisiológica (37 °C), e as fontes não comentam o efeito disso.
