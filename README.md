# 🏆 Copa do Mundo 2002: ETL & Data Analysis

## 📌 Sobre o Projeto
Este projeto demonstra um fluxo completo de **Engenharia e Análise de Dados** envolvendo o histórico e o desempenho das seleções que participaram da Copa do Mundo FIFA de 2002. Utilizando Python e a biblioteca Pandas, os dados brutos foram limpos, transformados e modelados para criar uma arquitetura relacional que alimenta um **Dashboard Interativo** no Power BI.

## 🛠️ Arquitetura de Dados (Pipeline ETL em Python)
O arquivo `scripts.py` é o grande motor deste repositório. O script não apenas formata os dados, mas aplica regras de negócio essenciais para garantir a confiabilidade da análise estatística. 

### Principais Transformações e Técnicas Utilizadas:
- **Entity Resolution (Resolução de Entidades):** Correção do contexto histórico da Alemanha, unificando os registros de "West Germany" e "East Germany". Isso garantiu que as agregações de títulos (1954, 1974 e 1990) e o histórico completo de gols fossem corretamente atribuídos à seleção alemã de 2002.
- **Isolamento Temporal (Filtros pré-2002):** Implementação de uma segmentação lógica para separar a "bagagem" que as equipes levaram para o torneio (gols e títulos de 1930 a 1998) do desempenho específico no evento de 2002.
- **Agregações Avançadas (`groupby` e `merge`):** Agrupamento iterativo das partidas para times que jogaram como mandantes (`team_a_name`) e visitantes (`team_b_name`), permitindo o cálculo do *Saldo de Gols* da competição.
- **Isolamento de Máximos (`drop_duplicates`):** Ordenação da base de dados de atacantes do maior para o menor número de gols, combinada com a remoção de duplicatas por país, para extrair com precisão apenas o artilheiro máximo de cada equipe.

## 🗂️ Carga (Load) e Estrutura de Arquivos
O processo finaliza exportando um modelo de múltiplas tabelas, perfeitamente desenhado para se relacionar no modelo estrela (Star Schema) do Power BI:
1. `goals_before_2002_teams.csv`: Retrospecto de gols totais das 32 seleções até a edição de 1998.
2. `all_winners.csv`: Histórico consolidado de títulos mundiais até 2002.
3. `stats_2002.csv`: As estatísticas isoladas do torneio de 2002 (Gols Pró, Gols Sofridos e Saldo de Gols).
4. `df_strikers.csv`: Artilharia principal de cada seleção no torneio.

## 📊 Dashboard Interativo no Power BI
As métricas e tabelas criadas no Python alimentam o `dashboard_worldcup_2002.pbix`, permitindo a exploração visual do desempenho de cada país. 

Abaixo, as visualizações e interações desenvolvidas na ferramenta:

*(Capturas de tela do dashboard interativo)*

![Visão Geral do Dashboard 1](Captura%20de%20tela%202026-05-29%20154929.png)

![Visão Geral do Dashboard 2](Captura%20de%20tela%202026-05-29%20154958.png)

![Visão Geral do Dashboard 3](Captura%20de%20tela%202026-05-29%20155135.png)

![Visão Geral do Dashboard 4](Captura%20de%20tela%202026-05-29%20161003.jpg)

## 🚀 Como Executar o Projeto Localmente
1. Realize o clone deste repositório.
2. Certifique-se de que possui o Python instalado e instale as dependências via terminal:
   ```bash
   pip install pandas
   ```
3. Execute o script de ETL:
   ```bash
   python scripts.py
   ```
4. Após o script gerar os arquivos .csv, abra o arquivo dashboard_worldcup_2002.pbix no Power BI Desktop.
5. Acesse "Transformar Dados" no Power BI para atualizar a raiz (caminho/path) dos arquivos locais, caso necessário.

Desenvolvido por Fabio Barbosa Gonsalez como parte da construção de um portfólio de Engenharia de Dados e Business Intelligence.