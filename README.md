# Determinantes da letalidade em acidentes nas rodovias federais brasileiras

Código e dados que reproduzem integralmente o artigo **"Determinantes da letalidade em acidentes
registrados nas rodovias federais brasileiras: uma aplicação de Modelos Lineares Generalizados"**
([PDF](artigo/artigo_sme0823.pdf)).

Fernando Lacerda Dantas — SME0823, Modelos de Regressão e Aprendizado Supervisionado II
Instituto de Ciências Matemáticas e de Computação, Universidade de São Paulo

## O que o trabalho faz

Ajusta um Modelo Linear Generalizado binomial com ligação logito para a probabilidade de que um
acidente atendido pela Polícia Rodoviária Federal resulte em vítima fatal, a partir de nove
preditoras categóricas que descrevem a via, o ambiente, o período e a dinâmica do evento.

| | |
|---|---|
| Treino | 2023 — 66.912 ocorrências, 7,14% com óbito |
| Teste | 2024 — 72.237 ocorrências, aberto uma única vez |
| Modelo selecionado | efeitos principais das nove preditoras, 33 parâmetros |
| Seleção | AIC, BIC, razão de verossimilhanças e validação cruzada em 10 partes |
| Desempenho em 2024 | AUC 0,809; calibração com intercepto 0,023 e inclinação 1,003 |

Maiores razões de chances: atropelamento de pedestre 10,1 (IC 95%: 8,9–11,4) e colisão frontal
6,9 (6,1–7,7), em relação à colisão traseira.

## Reprodução

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python obter_dados.py --baixar          # baixa a base da PRF e confere o SHA-256
jupyter notebook                        # executar notebooks/ na ordem numérica
```

Ou, sem abrir o Jupyter:

```bash
for n in notebooks/0*.ipynb; do jupyter nbconvert --to notebook --execute --inplace "$n"; done
```

Cada notebook depende dos arquivos gerados pelo anterior, e por isso eles precisam ser executados na
ordem numérica. O notebook `01` exige os dois arquivos originais da PRF; os demais partem das bases
tratadas em `dados/`, que acompanham o repositório. O tempo total é de cerca de cinco minutos, quase
todo no notebook `03` (oito modelos × dez partes da validação cruzada).

Os notebooks estão salvos **já executados**: todas as tabelas e figuras do artigo aparecem ao abrir,
sem rodar nada. Rodá-los recria a pasta `resultados/`, com as tabelas em CSV e as figuras do artigo;
ela não é versionada porque é saída, e não entrada.

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `obter_dados.py` | Baixa os microdados da PRF e confere a soma SHA-256 de cada arquivo |
| `notebooks/01_preparacao.ipynb` | Importação, limpeza, valores ausentes, harmonização de categorias, separação treino/teste |
| `notebooks/02_exploratoria.ipynb` | Descritiva, distribuição da resposta, associações e colinearidade |
| `notebooks/03_modelagem.ipynb` | Funções de ligação, oito candidatos, validação cruzada, razão de verossimilhanças, estimativas |
| `notebooks/04_diagnostico.ipynb` | Dispersão, resíduos, envelope simulado, alavancagem, influência, erros padrão robustos |
| `notebooks/05_predicao.ipynb` | Trade-off viés-variância, calibração, ponto de corte, avaliação no teste |
| `dados/` | Bases tratadas de treino e teste, com a coluna das partes da validação cruzada |
| `artigo/artigo_sme0823.pdf` | Artigo final |

A pasta `resultados/`, criada pelos notebooks, não está versionada.

## Origem dos dados

Microdados de acidentes da PRF, extração agrupada por ocorrência, 2023 e 2024, em
<https://www.gov.br/prf/pt-br/acesso-a-informacao/dados-abertos/dados-abertos-da-prf> (seção
Acidentes, opção Agrupados por ocorrência). Dados abertos sob o Decreto n.º 8.777/2016 e a Lei n.º
12.527/2011, de uso e redistribuição livres.

Os arquivos originais somam cerca de 40 MB e não estão versionados. `obter_dados.py` os baixa e
confere contra as somas registradas no artigo:

```
2e6a9eac714524822fc3150be4d0614e27c7f14aa674520c94e5d2e4089356dd  datatran2023.csv
a3b7423cf643acd5de12742f319d5456930b1f105b44df4b81fae560b40af64c  datatran2024.csv
```

Se o download automático falhar — a PRF hospeda os arquivos no Google Drive e a identificação muda a
cada republicação — o script informa o endereço e o nome esperado para o download manual.

## Determinismo

Os resultados são determinísticos. Há dois sorteios, ambos com semente fixa 2026: as dez partes da
validação cruzada, gravadas na base de treino pelo notebook `01`, e as cem simulações do envelope, no
notebook `04`.

Versões da execução que gerou o artigo, registradas em `sessao_computacional.txt`:

```
Python 3.13.18 · pandas 3.0.5 · numpy 2.5.3 · scipy 1.18.1
statsmodels 0.15.0 · scikit-learn 1.9.1 · matplotlib 3.11.2
```

## Onde cada tabela e figura do artigo são produzidas

Os arquivos abaixo são gravados em `resultados/` quando os notebooks são executados.

| Item do artigo | Notebook | Arquivo gerado |
|---|---|---|
| Tabela 1 — etapas de limpeza | 01 | `registro_limpeza.csv` |
| Tabela 2 — associação e GVIF | 02 | `associacao_resposta.csv`, `gvif.csv` |
| Tabela 3 — funções de ligação | 03 | `comparacao_ligacoes.csv` |
| Tabela 4 — modelos candidatos | 03 | `tabela_modelos.csv` |
| Tabela 5 — razão de verossimilhanças | 03 | `tabela_lrt.csv` |
| Tabela 6 — estimativas do modelo final | 03 | `coeficientes.csv` |
| Tabela 7 — razões bruta e ajustada | 03 | `razoes_bruta_ajustada.csv` |
| Tabela 8 — cenários | 03 | `cenarios.csv` |
| Tabela 9 — dispersão | 04 | `dispersao.csv` |
| Tabela 10 — viés-variância | 05 | `vies_variancia.csv` |
| Tabela 11 — desempenho | 05 | `metricas_validacao_cruzada.csv`, `metricas_teste.csv` |
| Tabela 12 — classificação no corte | 05 | `metricas_teste.csv` |
| Figura 1 — letalidade mensal | 02 | `fig_letalidade_mensal.pdf` |
| Figura 2 — letalidade por categoria | 02 | `fig_letalidade_categorias.pdf` |
| Figura 3 — letalidade por tipo de acidente | 02 | `fig_letalidade_tipo_acidente.pdf` |
| Figura 4 — número de veículos | 02 | `fig_veiculos.pdf` |
| Figura 5 — V de Cramér | 02 | `fig_cramer.pdf` |
| Figura 6 — envelope simulado | 04 | `fig_envelope.pdf` |
| Figura 7 — resíduos e alavancagem | 04 | `fig_residuos.pdf` |
| Figura 8 — distância de Cook | 04 | `fig_cook.pdf` |
| Figura 9 — resíduos em faixas | 04 | `fig_residuos_agrupados.pdf` |
| Figura 10 — viés e variância | 05 | `fig_vies_variancia.pdf` |
| Figura 11 — ROC, precisão–revocação e calibração | 05 | `fig_desempenho.pdf` |

Resultados citados no texto mas sem tabela própria são gravados na mesma pasta: a descritiva completa por
categoria (`tabela_descritiva.csv`), os valores ausentes (`valores_ausentes.csv`), as categorias
agrupadas (`categorias_agrupadas.csv`, `harmonizacao_categorias.csv`), a concordância entre ligações
(`concordancia_ligacoes.csv`), os erros padrão corrigidos pela dispersão
(`sensibilidade_dispersao.csv`) e robustos ao agrupamento por trecho (`erros_robustos.csv`), e a
calibração por decis no teste (`calibracao_teste.csv`).

## Observação sobre os nomes dos campos

O campo `condicao_metereologica` vem grafado com erro na própria base da PRF, e é assim que aparece
no código.

## Licença

Código sob licença MIT (ver `LICENSE`). Os microdados da PRF são dados abertos governamentais e
mantêm a sua própria licença de origem.
