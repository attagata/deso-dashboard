# ATT LastWar Engine · instruções de descoberta

Escopo: apenas docs/att-lastwar-engine nesta fase. Estas instruções orientam agentes e não impõem controles de acesso no GitHub.

1. Ler README.md e o contrato v2 em ../TECHNICAL.md. Distinguir fato observado, relato, hipótese e proposta. Vincular mudanças de decisão a evidências datadas.
2. Usar apenas amostras sintéticas nos testes versionados. Excluir credenciais, cookies, tokens, dumps de sessão, capturas e dados individuais reais dos artefatos de pesquisa.
3. Durante a descoberta, manter testes offline e sem efeitos externos. Não alterar public/data, workflows, permissões, dependências, configuração do Pages ou o painel. Não contratar serviços nem vincular contas do jogo.
4. Para conectores futuros, exigir permissão documentada, limites e custo conhecidos. Em falha de autenticação interromper a execução. Respeitar cotas e manter o histórico válido. Uma falha de coleta nunca representa aliança vazia.
5. Registrar BLOCK, PARTIAL ou REVIEW e o motivo. Nenhum resultado autoriza publicação. Propor revisão humana para identidades incertas. Não deduzir saídas ou tempo de jogo.
6. Antes de entregar, rodar python3 docs/att-lastwar-engine/harness.py, revisar o diff e informar cenários testados e limitações. Ao mudar uma regra, incluir caso de regressão. Propor qualquer mudança no contrato do painel separadamente e manter sua documentação PT/EN sincronizada se alterada.
