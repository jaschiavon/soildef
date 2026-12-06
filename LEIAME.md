# soildef.py — reimplementação do SOILDEF 3.0 (Aoki-Lopes)

O RECARQ.EXE é o **SOILDEF 3.0** ("Soil Deformation Program", de P.C. Aoki e N. Aoki, 1989), compilado em Turbo Basic.
O `soildef.py` lê os mesmos arquivos (OBRA, SOLO, CARGA e PONTOS.DAT) e grava `RESULTS_PY.DAT` no formato original:
`ponto, recalque de ponta, recalque de atrito, recalque total` (em cm).

Unidades: cm, kgf, kgf/cm (atrito) e kgf/cm² (módulo E).

## Como usar

    python soildef.py PASTA              # modo compatível com o SOILDEF (padrão)
    python soildef.py PASTA --correto    # Mindlin correto, sem as particularidades do SOILDEF

## Validação (pasta VALIDACAO)

Exemplo com 78 estacas, 77 pontos e 9 camadas. A comparação de `RESULTS_PY.DAT` com
`RESULTS_SOILDEF_ORIGINAL.DAT` dá **erro máximo de 0,003%** nas três colunas.

## Duas particularidades do SOILDEF, descobertas na validação

1. **Erro de parênteses no 4º termo da solução de Mindlin.** O programa usa
   `(3-4ν)·[(z+c)² − 2cz] / R2³`, mas o correto é `[(3-4ν)(z+c)² − 2cz] / R2³`.
   Isso foi confirmado assim: a expressão do SOILDEF não anula a tensão vertical na superfície livre; a correta anula.
2. **Contribuições negativas descartadas.** Na soma de Steinbrenner, o programa ignora a contribuição de uma carga numa camada quando ela é negativa.
   Isso acontece nas camadas situadas entre o ponto e cargas mais profundas que ele (estacas mais longas que a profundidade do ponto).

Neste exemplo, as duas particularidades juntas fazem o resultado diferir do Mindlin correto entre −23% e +5%.

**Para pavimentos, com carga na superfície (c = 0), nenhuma das duas tem efeito:** os dois modos coincidem com Boussinesq + Steinbrenner.

## Limitações

- O elemento prismático ("P") foi implementado a partir da descrição do arquivo CargaARQ.doc, mas não foi validado. Não havia nenhum resultado do original com esse tipo de elemento.
- O RESULTS.DAT do primeiro exemplo (48 linhas) não corresponde ao PONTOS.DAT de 78 pontos enviado junto. Por isso, a pasta EXEMPLO_78_ESTACAS traz só o cálculo da versão em Python.
