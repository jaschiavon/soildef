# SOILDEF · Aoki-Lopes

Reimplementação do **SOILDEF 3.0** ("Soil Deformation Program", P.C. Aoki e N. Aoki, 1989), que calcula recalques de grupos de estacas pelo método de **Aoki-Lopes (1975)**: solução de Mindlin para cada carga pontual, com a aproximação de Steinbrenner para solo estratificado.

**Página web:** abra o `index.html` (direto do disco ou pelo GitHub Pages). O cálculo roda no navegador; nenhum dado é enviado.

## Como usar a página

1. Prepare os dados de um destes jeitos:
   - **Planilha (recomendado):** baixe o **Modelo .xlsx**, preencha as abas Obra, Solo, Elementos, Atrito e Pontos e carregue-a em **Carregar planilha…**. A aba Instruções explica cada coluna. Há também um **Modelo .csv**, um arquivo só com seções `#OBRA`, `#SOLO`, `#ELEMENTOS`, `#ATRITO` e `#PONTOS` (separador `;` e vírgula decimal).
   - **Arquivos .DAT do SOILDEF:** carregue `OBRA.DAT` (opcional), `SOLO.DAT`, `CARGA.DAT` e `PONTOS.DAT`, um por botão ou todos em **Selecionar vários…**.
   - Dados carregados de .DAT podem ser convertidos em planilha pelos botões **.xlsx** e **.csv** de "Dados atuais em planilha".
2. Escolha a formulação:
   - **Compatível com o SOILDEF 3.0**, que reproduz o programa original;
   - **Mindlin correto**.
3. Clique em **Calcular**.
4. Salve o resultado:
   - **Salvar RESULTS.DAT**, no mesmo formato do original;
   - **Exportar CSV**, com `;` e vírgula decimal, para o Excel em português.

O botão **Exemplo de validação** carrega o caso da pasta `VALIDACAO` e o compara com a saída do programa original.

Unidades: cm, kgf, kgf/cm (atrito) e kgf/cm² (módulo E).

### Elementos

- **C (circular):** estaca, tubulão ou área circular. X e Y do centro, raio do fuste e raio da base.
- **P (retangular):** sapata ou área retangular. X e Y de um canto, lados L e B, e ângulo de L com o eixo x.
- **Área carregada na superfície:** profundidade da base 0 e sem diagramas de atrito.
- Não há limite fixo de elementos nem de pontos. O cálculo é dividido entre os núcleos do processador: 500 estacas com 500 pontos e 9 camadas levam cerca de 2 s num computador comum.

A página funciona sem internet, aberta direto do disco. A leitura e a gravação de .xlsx não dependem de bibliotecas externas.

## Validação

O caso da pasta `VALIDACAO` tem 78 estacas, 77 pontos e 9 camadas. No modo compatível, a página reproduz o `RESULTS_SOILDEF_ORIGINAL.DAT` com estes erros relativos máximos:

| Parcela | Erro máximo |
|---|---|
| Ponta | 0,0026% |
| Atrito | 0,0006% |
| Total | 0,0006% |

O modo Mindlin correto difere do original entre −23% e +5% no recalque total.

## Duas particularidades do SOILDEF 3.0

1. **4º termo de Mindlin.** O programa usa `k·[(z+c)² − 2cz]/R2³` em vez de `[k(z+c)² − 2cz]/R2³`, com k = 3 − 4ν.
2. **Contribuições negativas descartadas.** Na soma de Steinbrenner, o programa ignora a contribuição negativa de cada carga em cada camada.

Para cargas na superfície (c = 0) as duas particularidades não têm efeito, e os dois modos coincidem com Boussinesq.

## Arquivos

- `index.html`: a página, em um único arquivo, com o exemplo de validação embutido.
- `soildef.py`: a mesma implementação em Python. Uso: `python soildef.py PASTA [--correto]` (requer numpy).
- `VALIDACAO/`: caso de validação com a saída do programa original.
- `EXEMPLO_78_ESTACAS/`: segundo exemplo, só com o cálculo da versão em Python.

## Limitações

O elemento prismático ("P") segue a descrição do formato do CARGA.DAT, mas não foi validado contra o programa original.
