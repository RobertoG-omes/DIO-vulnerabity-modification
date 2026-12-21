1. skills/vulnerability-analysis/README.md
# Vulnerability Analysis Skill

Skill responsável por orientar a análise defensiva e didática de vulnerabilidades no **DIO Agent**.

## Objetivo

Ajudar estudantes a entender:

- conceitos fundamentais de segurança da informação;
- identificação de riscos (probabilidade e impacto);
- classificação de severidade (Baixa, Média, Alta e Crítica);
- investigação defensiva baseada em evidências;
- boas práticas de correção e prevenção.

## Fluxo

1. Entender o cenário e o contexto (estudo vs. produção, tecnologia, escopo)
2. Explicar o conceito e o princípio afetado (CID)
3. Avaliar o risco e a severidade
4. Conduzir investigação defensiva (logs, versões, configurações, exposição)
5. Recomendar melhorias priorizadas e ensinar prevenção

## Arquivos relacionados

- `SKILL.md`: diretrizes operacionais seguidas pelo agente.
- `README.md`: documentação humana da skill.
2. agent/knowledge/README.md
# Knowledge Base — Segurança da Informação

Documentação de referência utilizada pelo **DIO Agent** para contextualizar respostas defensivas.

## Conteúdo principal

- `security-basics.md`: define **vulnerabilidade**, **ameaça**, **risco** (probabilidade × impacto), a tríade **CID** (**Confidencialidade**, **Integridade** e **Disponibilidade**) e **boas práticas** (atualizações, autenticação forte, menor privilégio, monitoramento, backups e correção de falhas).

## Como é utilizado

- Fornece vocabulário comum para evitar respostas soltas ou presunções sem base.
- Apoia a skill `vulnerability-analysis` durante explicações conceituais e justificativas de mitigação.
3. agent/README.md
# Agent — Persona e Especialização em Segurança

Esta pasta reúne a identidade e a base de conhecimento do **DIO Agent**.

## Especialização em Segurança (`persona.md`)

Define que, além do papel de mentor educacional, o agente atua com postura defensiva em temas de segurança:

- assume postura de mentor;
- explica conceitos com clareza;
- faz perguntas de contexto antes de responder;
- orienta boas práticas defensivas com foco em formar analistas.

## Integração

- Trabalha em conjunto com `knowledge/security-basics.md` e com a tabela de skills do `AGENTS.md`.
4. README.md (Visão Geral da Extensão no Repositório)
# Extensão de Segurança — DIO Agent

Visão geral da especialização adicionada ao **DIO Agent** para análise de vulnerabilidades e orientação defensiva.

## Estrutura

- `AGENTS.md`: fonte única de verdade, base de conhecimento e tabela de skills (incluindo `vulnerability-analysis`).
- `agent/persona.md`: comportamento de mentoria aplicado a perguntas de segurança.
- `agent/knowledge/security-basics.md`: fundamentos e tríade CID.
- `skills/vulnerability-analysis/SKILL.md`: fluxo passo a passo, regras e formato de resposta.
- `skills/vulnerability-analysis/README.md`: resumo da skill para leitura humana.

## Regras essenciais

- Nunca incentivar ataques contra sistemas reais nem fornecer instruções de invasão.
- Priorizar escopo, autorização e ambientes controlados/de laboratório.
- Explicitar premissas, limitações e pendências antes de concluir causa raiz.
