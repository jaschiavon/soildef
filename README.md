# SOILDEF · Aoki-Lopes

Reimplementação do **SOILDEF 3.0** ("Soil Deformation Program", P.C. Aoki e N. Aoki, 1989), que calcula recalques de grupos de estacas pelo método de **Aoki-Lopes (1975)**: solução de Mindlin para cada carga pontual, com a aproximação de Steinbrenner para solo estratificado.

**Página web:** abra o `index.html` (direto do disco ou pelo GitHub Pages). O cálculo roda no navegador; nenhum dado é enviado.

## Como usar a página

1. Prepare os dados de um destes jeitos:
   - **Planilha (recomendado):** baixe um dos dois modelos, preencha e carregue em **Carregar planilha…**. A aba Instruções explica cada coluna.
     - **Com sondagens SPT:** abas Obra, Solo, Sondagens, Estacas e Pontos. Por estaca: diâmetro, comprimento, sondagem, tipo de estaca e carga no topo. O atrito e a carga na base são calculados.
     - **Com cargas informadas:** abas Obra, Solo, Elementos, Atrito e Pontos. Por elemento: carga na base e diagramas de atrito. Serve também para sapatas e áreas carregadas.
     - A leitura reconhece as colunas pelo título, então aceita os dois modelos, planilhas que misturem os dois tipos de elemento e planilhas de versões anteriores. Não altere os títulos das colunas.
     - Cada modelo tem também versão .csv: um único arquivo com uma seção por aba (`#OBRA`, `#SOLO`, `#SONDAGENS`, `#ESTACAS`...), separador `;` e vírgula decimal.
     - As colunas Solo, Tipo (C/P) e Tipo de estaca do .xlsx têm lista suspensa.
   - **Arquivos .DAT do SOILDEF:** carregue `OBRA.DAT` (opcional), `SOLO.DAT`, `CARGA.DAT` e `PONTOS.DAT`, um por botão ou todos em **Selecionar vários…**.
   - Os dados carregados podem ser salvos em planilha pelos botões **.xlsx** e **.csv** de "Dados atuais em planilha". O arranjo é escolhido sozinho: modelo SPT se todas as estacas usam sondagem, modelo de cargas se nenhuma usa, e planilha completa se houver os dois tipos.
2. Escolha a formulação. As duas opções são independentes:
   - **4º termo de Mindlin:** como no SOILDEF 3.0 ou correto;
   - **Desprezar contribuições negativas:** por carga e por camada (ligado por padrão).
   Com as duas opções do SOILDEF, o resultado reproduz o programa original.
3. Informe o **Ep padrão** (kgf/cm², padrão 210 000) e a distância abaixo da base em que se calcula o recalque do solo de cada elemento (padrão 1 cm).
4. Clique em **Calcular**.
5. Salve o resultado:
   - **Salvar RESULTS.DAT**, no mesmo formato do original;
   - **Exportar CSV**, com `;` e vírgula decimal, para o Excel em português.

A aba Pontos é opcional. Sem pontos, a página calcula só o recalque no topo dos elementos.

### Revisão dos dados de entrada

Depois de carregar os dados, a seção **Revisão dos dados de entrada** mostra cada aba (Obra, Solo, Sondagens, Estacas ou Elementos, Atrito e Pontos) numa tabela que pode ser editada:

- **Edição:** os valores são alterados direto nas células. Solo, tipo de estaca e tipo C/P têm lista de opções. O botão **+ Linha** acrescenta uma cópia da última linha, com o número seguinte (elementos e pontos), a camada seguinte (solo) ou 1 m abaixo (sondagens). O **×** exclui a linha, e o campo de filtro mostra só as linhas que contêm o texto digitado.
- **Conferência:** a página confere os dados enquanto você digita, com a mesma leitura e as mesmas mensagens das planilhas. A coluna Linha corresponde ao número citado no erro, e a linha com erro fica destacada.
- **Aplicar:** **Aplicar alterações** passa a usar os dados editados no cálculo e descarta os resultados anteriores. **Descartar** volta aos dados aplicados. Para guardar a versão editada, use "Dados atuais em planilha".
- **Planilha com erro:** se a planilha carregada tiver erro, ela abre na revisão, na aba do erro, para ser corrigida na própria página.
- **Indicadores:** número de elementos, carga total no topo, faixa de comprimentos, sondagens, perfis, camadas e pontos.
- **Gráficos:** acompanham a aba aberta e as alterações ainda não aplicadas.
  - Solo: perfis de cálculo com o E de cada camada (cor em escala logarítmica) e o ν.
  - Sondagens: tipo de solo e NSPT por metro, com a profundidade da ponta das estacas que usam cada sondagem.
  - Estacas, Elementos e Atrito: o perfil do elemento selecionado, com o E do perfil, a sondagem, o elemento entre o topo e a base, o diagrama de atrito e o esforço normal ao longo do fuste. Nas estacas com sondagem aparecem também R lateral, R ponta e FS.
- **Planta:** clicar numa linha destaca o elemento ou o ponto na planta. Clicar num elemento ou ponto da planta abre a sua linha na revisão.

### Capacidade de carga pelas sondagens SPT

Em vez de informar a carga na base e os diagramas de atrito, uma estaca circular pode ser calculada a partir de uma sondagem:

- **Aba Sondagens:** uma linha por ensaio, com Sondagem (por exemplo, SP-01), Prof. (m), NSPT e Solo (um dos 15 tipos de Aoki-Velloso). Pode haver quantas sondagens forem necessárias. O NSPT de cada linha vale para a camada entre a profundidade da linha anterior (ou 0) e a desta linha.
- **Aba Estacas** (modelo SPT): Estaca, X, Y, Diâmetro do fuste, Diâmetro da base (em branco = fuste), Prof. da base, Cota de arrasamento (opcional), Sondagem, Tipo de estaca (Franki, Metálica, Pré-moldada, Escavada, Escavada com bentonita, Hélice contínua ou Raiz) e Carga no topo Q (kgf). Na planilha completa, as mesmas informações ficam nas colunas Sondagem, Tipo de estaca e Carga no topo da aba Elementos, com PB em branco e sem linhas na aba Atrito.
- **Métodos:** Aoki-Velloso (1975), com F1 e F2 por tipo de estaca, ou Décourt-Quaresma (1978), com α e β de Décourt (1996). O método é escolhido na página.
  - Aoki-Velloso: ponta com o NSPT da camada da base; atrito com K·α·N/F2 em cada camada.
  - Décourt-Quaresma: atrito com β·10·(N/3 + 1) kPa, com 3 ≤ N ≤ 50; ponta com α·C·Np, sendo Np a média do NSPT da camada da base, da de cima e da de baixo.
- **Cota de arrasamento:** profundidade do topo da estaca (cm), contada a partir da boca do furo, como a Prof. da base. Em branco vale 0. Acima do arrasamento não há atrito: as camadas da sondagem acima dele não entram na resistência lateral nem na transferência de carga.
- **Transferência de carga:** a carga Q desce pelo fuste e cada camada absorve até a sua resistência lateral. O diagrama de atrito só vai até a profundidade em que o esforço normal zera, e o atrito nunca é negativo. Se o esforço zerar antes da ponta, a carga na base é zero e não há recalque devido à ponta. Se sobrar esforço, a carga na base é Q − atrito total.
- **Saída:** tabela com R lateral, R ponta, R última, Q, FS = R última / Q (destacado quando menor que 2), a profundidade em que o esforço zera e a carga na base. O CSV traz também o detalhe por camada.

### Recalque no topo dos elementos

Para cada elemento, a página calcula:

- **W solo:** recalque do solo no eixo do elemento, logo abaixo da base, devido a todos os elementos (ponta + atrito).
- **Encurtamento elástico:** δ = [PB·(L − za) + ∫ f(z)·(z − za) dz] / (Ep·A), do topo (cota de arrasamento za, 0 se não for informada) até a base, com a carga no topo P = PB + atrito total. Cada trecho de atrito tem variação linear, e a integral é exata.
- **W topo** = W solo + encurtamento elástico.

Ep e a área da seção podem ser informados por elemento, nas colunas "Ep (kgf/cm²)" e "Área da seção (cm²)" da aba Elementos. Em branco, valem o Ep padrão e a área do fuste: π·r² (C) ou L·B (P). A coluna "Perfil" escolhe o perfil de solo usado no cálculo de W solo do elemento.

A coluna "Cota de arrasamento (cm)" existe nos dois modelos. No modelo com cargas informadas, ela deve ser menor que a Prof. da base, e nenhum diagrama de atrito pode começar acima dela. O solo acima do arrasamento continua no cálculo dos recalques: o meio de Mindlin começa em z = 0. Os arquivos .DAT e as planilhas sem essa coluna usam arrasamento 0.

### Mapa de isovalores

A seção **Isovalores de recalque** traça curvas de igual recalque com faixas de cor e rótulos. Há duas fontes de dados:

- **Topo dos elementos (X-Y):** usa só os valores no topo de cada elemento, nas coordenadas X-Y do seu centro. Os centros são ligados por triangulação de Delaunay, e o mapa fica dentro do contorno do grupo. Triângulos muito achatados na borda (elementos quase alinhados) são descartados. A interpolação pode ser:
  - **Suave (padrão):** cúbica de Clough-Tocher, polinomial por partes com continuidade de inclinação (C1) entre triângulos. As inclinações nos nós vêm de um ajuste local de quadrática por mínimos quadrados. As curvas passam exatamente pelos valores de cada elemento;
  - **Linear:** plano em cada triângulo. As grandezas são W topo, W solo e encurtamento elástico.
- **Malha na profundidade z:** recalque do solo numa malha regular em planta. Os parâmetros são profundidade z, perfil, malha (30, 50 ou 90 divisões) e grandeza (W total, ponta ou atrito). Use z abaixo das pontas (por exemplo, 1 cm abaixo), para que os nós não caiam sobre as cargas.

A equidistância é automática ou informada. A figura sai em PNG e os dados em .csv, para Surfer, QGIS ou Excel.

O botão **Exemplo de validação** carrega o caso da pasta `VALIDACAO` e o compara com a saída do programa original.

Unidades: cm, kgf, kgf/cm (atrito) e kgf/cm² (módulo E).

### Elementos

- **C (circular):** estaca, tubulão ou área circular. X e Y do centro, raio do fuste e raio da base.
- **P (retangular):** sapata ou área retangular. X e Y de um canto, lados L e B, e ângulo de L com o eixo x.
- **Área carregada na superfície:** profundidade da base 0 e sem diagramas de atrito.
- Não há limite fixo de elementos nem de pontos. O cálculo é dividido entre os núcleos do processador: 500 estacas com 500 pontos e 9 camadas levam cerca de 2 s num computador comum.

A página funciona sem internet, aberta direto do disco. A leitura e a gravação de .xlsx não dependem de bibliotecas externas.

## Validação

O caso da pasta `VALIDACAO` tem 78 estacas, 77 pontos e 9 camadas. Com as duas opções do SOILDEF, a página reproduz o `RESULTS_SOILDEF_ORIGINAL.DAT` com estes erros relativos máximos:

| Parcela | Erro máximo |
|---|---|
| Ponta | 0,0026% |
| Atrito | 0,0006% |
| Total | 0,0006% |

Com o 4º termo correto e as contribuições negativas incluídas, o resultado difere do original entre −23% e +5% no recalque total.

## Duas particularidades do SOILDEF 3.0

1. **4º termo de Mindlin.** O programa usa `k·[(z+c)² − 2cz]/R2³` em vez de `[k(z+c)² − 2cz]/R2³`, com k = 3 − 4ν.
2. **Contribuições negativas descartadas.** Na soma de Steinbrenner, o programa ignora a contribuição negativa de cada carga em cada camada.

Na página, as duas são opções separadas. Descartar as contribuições negativas é uma prática comum em fundações, e pode ser usado também com o 4º termo correto.

Para cargas na superfície (c = 0) as duas particularidades não têm efeito, e o cálculo coincide com Boussinesq.

O encurtamento elástico dos elementos não existe no SOILDEF 3.0 e não entra no RESULTS.DAT.

## Arquivos

- `index.html`: a página, em um único arquivo, com o exemplo de validação embutido.
- `soildef.py`: a mesma implementação em Python. Uso: `python soildef.py PASTA [--correto]` (requer numpy).
- `VALIDACAO/`: caso de validação com a saída do programa original.
- `EXEMPLO_78_ESTACAS/`: segundo exemplo, só com o cálculo da versão em Python.

## Limitações

O elemento prismático ("P") segue a descrição do formato do CARGA.DAT, mas não foi validado contra o programa original.
