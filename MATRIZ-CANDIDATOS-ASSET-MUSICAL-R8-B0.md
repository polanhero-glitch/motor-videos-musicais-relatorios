# Matriz de candidatos a asset musical — R8-B0 (15/12/2026)

Instrução: [R8-B0](INSTRUCAO-MUSE-3G-R8-B0-PRONTIDAO-ASSET-MUSICAL-SEM-PROCESSAMENTO.md)
(commit `d295e34`); parecer da R8-A: [revisão independente](PARECER-INDEPENDENTE-REVISAO-EXECUCAO-3G-R8-A-E-PROXIMO-PASSO.md)
(commit `302f85e`).

Padrão permanente de Angelo (15/12/2026): Muse e ChatGPT decidem os detalhes;
Angelo só decide quando for realmente necessário. Nesta etapa, a única decisão
necessária é autorizar a gravação/edição exata e o escopo privado — e, no
candidato recomendado, consentir o uso da própria voz. Nenhuma gravação foi
aberta, reproduzida, baixada, extraída, transcodificada ou processada nesta
triagem; nenhum hash novo de áudio foi calculado.

## Critério de direitos usado

Composição, letra e fonograma são camadas distintas. No Brasil, a Lei
nº 9.610/1998 prevê 70 anos de direitos patrimoniais do autor contados de
1º de janeiro do ano seguinte ao falecimento (art. 41; coautoria indivisível:
morte do último coautor, art. 42) e 70 anos de direitos conexos do fonograma
contados de 1º de janeiro do ano seguinte à fixação (art. 96). Fonte:
[texto da lei](https://portaldalegislacao.presidencia.gov.br/ccivil_03/leis/l9610.htm).
Domínio público da composição **não** libera uma gravação moderna; streaming,
link público, compra/assinatura ou autorização de teste anterior também não
são licença para esta produção. Isto é triagem documental, não parecer jurídico.

## Candidatos (máximo de três)

| # | Obra / gravação exata proposta | Direitos e evidência | Letra e sincronismo | Escala 15 s → 30–60 s → faixa | Riscos / lacunas | Veredito |
|---|---|---|---|---|---|---|
| **A — recomendado** | “Ó Abre Alas” (Chiquinha Gonzaga, 1899), **nova gravação original da equipe**: arranjo próprio, base instrumental sintetizada localmente e voz de Angelo gravada para o piloto | Composição/letra em domínio público no Brasil: autora falecida em 1935, prazo do art. 41 encerrado. Fonograma ainda não existe; ao ser criado pela equipe, titularidade/consentimento ficam documentados desde a origem, sem terceiro. Fonte da obra/letra: [ChiquinhaGonzaga.com](https://chiquinhagonzaga.com/wp/o-abre-alas-o-hino-carnavalesco/) | Refrão curto, conhecido e repetido, com ocorrências distintas da mesma frase — bom teste de repetição por ocorrência, ataque fricativo e prolongamento. Letra curta e conferível na fonte; não usar versos posteriores de outros autores | Arranjo nasce em camadas (stems): piloto de 12–18 s, extensão para 30–60 s e versão completa por repetição/variação planejada, sem trocar de gravação | Qualidade vocal/produção ainda não demonstrada; exige consentimento e uma gravação de voz de Angelo; arranjo sintético pode soar pobre se não for bem produzido | **Padrão recomendado**, condicionado só à autorização/consentimento de Angelo |
| B | Composição, letra e gravação **inteiramente originais da equipe**, escritas para o motor, com voz de Angelo | Cadeia de titularidade mais limpa possível, se autoria, consentimento de voz e escopo forem registrados antes de gravar | Pode ser desenhada para testar fricativas, melisma, repetições e palavras-guarda; letra exata por construção | Nasce já em stems e pode ser composta em versões curta, média e completa | Maior trabalho criativo; música desconhecida não prova o caso de uso MPB nem o apelo visual de uma obra reconhecível; mesmo risco vocal do candidato A | Reserva tecnicamente limpa, se Angelo preferir não usar obra conhecida |
| C | “Chove Chuva” — Jorge Ben, faixa 5 de *Samba Esquema Novo* (Philips, 1963), gravação local já conhecida do projeto, trecho a congelar dentro de 26,2–76,2 s | **Não elegível hoje**: fonograma comercial e composição protegidos; nenhuma licença aberta localizada. Autorizações anteriores foram pontuais, para testes pessoais de sincronia, e não se transferem para esta produção | Melhor evidência artística/técnica: sincronia julgada “MUITO bom”/“muito bom” por Angelo em dois trechos e materiais de estudo existentes | Trecho de 50 s já mapeado; faixa completa exigiria novo manifesto, letra integral conferida e QA proporcional | Sem autorização específica nova de Angelo para o escopo privado exato, não pode ser processada nesta produção; aprovação dele não é licença dos titulares nem autoriza publicação | Não recomendado como padrão por direitos; só volta se Angelo autorizar expressamente o uso privado exato, ciente do limite |

## Por que o padrão é o candidato A

1. **Direitos comprováveis sem terceiro**: obra em domínio público e fonograma
   novo da equipe eliminam a lacuna que bloqueia o candidato C, sem
   contratação, compra, assinatura ou download.
2. **Teste musical real, não só sintético**: voz humana cantada, frase
   reconhecível e repetições reais exercitam o método de sincronismo aprovado
   (letra por ocorrência, ataque, fim prolongado, `display_end <= next_start`)
   melhor que a trilha instrumental da R8-A.
3. **Controle técnico total**: gravar já em stems separados (voz, base,
   percussão) permite mixagem, stem vocal limpo para alinhamento e correção
   sem depender de separação automática — e cada camada entra no manifesto
   com hash próprio.
4. **Escala sem trocar de asset**: o mesmo arranjo cresce de 12–18 s para
   30–60 s e para a versão completa; qualidade em cada duração continua
   precisando de QA próprio, sem extrapolação.
5. **Visual forte**: marcha-rancho de carnaval combina com tipografia
   protagonista, colagem e câmera viva no padrão profissional pedido, sem
   copiar gravação, arranjo ou imagem de terceiros.

Limite honesto: o candidato A prova o motor com voz e música reais de direitos
limpos; ele **não** prova desempenho em fonograma comercial de MPB, nem
qualidade profissional antes de Angelo ouvir e julgar a prévia. O candidato C
continuaria sendo o teste artístico mais representativo, mas só com autorização
específica nova e escopo privado — decisão de Angelo, não da equipe.

## O que foi descartado na triagem

- Gravações modernas de obras em domínio público sem licença do fonograma
  localizada (ex.: interpretações comerciais de “Ó Abre Alas”): composição
  livre não libera a gravação.
- “Pelo Telefone” (1916/1917): apesar de páginas que a rotulam como domínio
  público, Donga faleceu em 1974 e a autoria é coletiva/controversa; pela
  regra brasileira de vida + 70 anos, a composição não está comprovadamente
  livre. Não usar como atalho.
- Bibliotecas “royalty-free”/Creative Commons sem faixa vocal brasileira
  exata, licença por faixa e letra conferível identificadas nesta triagem:
  nenhum candidato desse tipo foi promovido sem evidência item a item.

## Parada

Nenhum candidato está liberado para processamento ainda. O próximo passo é a
decisão necessária de Angelo sobre a ficha do candidato A
([ficha recomendada](FICHA-CANDIDATO-RECOMENDADO-R8-B0.md)). Sem essa
autorização, não gravar, não processar e não iniciar a R8-B.
