# ATT LastWar Engine · v0.1

19/12/2026 · Descoberta · **Coleta automática bloqueada por falta de fonte validada**

Objetivo: produzir uma observação diária da DeSo / Death Soldiers, servidor 2052, sem iOS, intervenção diária ou custo incremental de serviços. O painel atual permanece independente. Uma API própria poderia servir dados já coletados. Ela não resolve a aquisição.

## Registro de evidências

| ID | Origem e observação | Consequência |
| --- | --- | --- |
| E01 | Teste do administrador em 19/12. Plano Player do LastWar Tools exibia 50 tokens diários, ranking por 1, membros por 2 e upgrade para chaves. | Saldo do site não comprova acesso gratuito à API. |
| E02 | Ranking 2052 devolveu erro de autenticação com resposta de 87 bytes. Outros servidores também falharam segundo o administrador. A busca de jogador indicou erro de formato. | Causa desconhecida. Nenhum CSV ou campo de atividade foi validado. |
| E03 | [Documentação do fornecedor](https://api.lastwar.tools/docs) consultada em 19/12 descreve chave de API e fila compartilhada. | A fila dispensa sessão própria em consultas compatíveis. A chave continua necessária. |
| E04 | [LastRank](https://lastrank.fun/last-war-api) anunciava plano inicial de US$ 9/mês. | Fora do orçamento atual. |
| E05 | [Contrato do dashboard](../TECHNICAL.md#4-contrato-dos-dados) v2. | Uma captura por data e identidade interna persistente. |

Não identificamos uma API pública oficial autorizada para esse uso. A ausência de documentação localizada não prova inexistência. Revalidar preços, permissão para coleta e republicação e cobertura do servidor antes de qualquer piloto.

## Decisões de arquitetura

| Registro | Estado | Decisão e consequência |
| --- | --- | --- |
| ADR-001 | Adotada na descoberta | Manter os artefatos nesta pasta em branch isolada para aproveitar o contrato existente. Reavaliar repositório próprio antes do primeiro serviço executável. |
| ADR-002 | Proposta | Conector somente leitura → validação → conversão v2 → área de revisão. Preservar o último dia válido em qualquer falha. |
| ADR-003 | Proposta | Executar coleta determinística agendada no Debian. IA opcional para resumir exceções, sem autoridade para alterar identidades ou publicar. |
| ADR-004 | Em aberto | Adiar FastAPI, banco, modelo local e agendamento até medir cobertura e necessidade. |

### Contrato mínimo do piloto

Guardar em área privada a origem, horário com fuso, versão do adaptador e contagem esperada. Derivar a data de observação em America/Sao_Paulo. Mapear o ID externo estável para o player_id histórico com revisão inicial. Preservar nome, rank, base_level, power_m em milhões e última atividade conforme o contrato. Campo desconhecido permanece null quando permitido. Sem atividade disponível, classificar a fonte como parcial. Uma ausência isolada não é evento de saída.

## Plano de validação proposto

1. **P0 · Permissão.** Obter referência verificável sobre automação, custo, limites e redistribuição pública. Registrar URL, data, escopo e restrições. Se algum item ficar indefinido, manter bloqueio.
2. **P1 · Amostra.** Com uma fonte aprovada, comparar uma coleta com uma referência contemporânea do jogo. Conferir total, IDs únicos, precisão do poder, HQ, patente e atividade. Histórico antigo não comprova o estado atual.
3. **P2 · Repetibilidade.** Propor três dias consecutivos em modo de simulação. Medir cobertura por campo, falhas, custo e duplicatas. Reprocessar cada entrada duas vezes e comparar o conteúdo normalizado.
4. **P3 · Compatibilidade.** Em cópia descartável do dashboard, validar o candidato com npm run validate:data, npm test e npm run build. Revisar diferenças antes de decidir sobre publicação.

**Critério proposto para avançar:** P0 comprovado, três coletas completas sem custo de serviço, nenhuma duplicata ou identidade ambígua, todos os campos essenciais disponíveis e validação v2 aprovada. Caso contrário registrar resultado parcial ou bloqueado e manter o fluxo atual. Não preencher lacunas com estimativas.

## Operação da descoberta

- [Instruções para agentes](AGENTS.md)
- Executar `python3 docs/att-lastwar-engine/harness.py` na raiz. O ensaio usa cenários sintéticos em memória e testa apenas a decisão de encaminhar uma amostra para revisão. Não verifica o fornecedor, o JSON v2 ou o deploy.
- Para cada nova descoberta, acrescentar ID, data, fonte, observação, limitações e decisão afetada. Preservar registros anteriores e indicar qual evidência os substitui.
