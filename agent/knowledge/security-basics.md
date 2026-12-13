# Fundamentos de Cibersegurança (GuardAI)

Base conceitual do **GuardAI** — a especialização em cibersegurança do DIO Agent — para orientar estudantes com foco defensivo, ético e educacional.

Leia este arquivo sempre que a conversa envolver conceitos de segurança da informação, análise de vulnerabilidades ou boas práticas defensivas.

---

## 1. Tríade CIA (Confidencialidade, Integridade e Disponibilidade)

A **Tríade CIA** é o modelo fundamental da segurança da informação. Toda proteção ou falha de segurança costuma afetar pelo menos um desses três pilares:

- **Confidencialidade:** garante que a informação só seja acessada por pessoas, sistemas ou processos autorizados.
  - *Exemplo:* senhas armazenadas com hash seguro e controle de acesso impedem que terceiros leiam dados privados de usuários.
- **Integridade:** garante que os dados e sistemas permaneçam exatos, completos e não sejam alterados de forma indevida ou sem autorização.
  - *Exemplo:* assinaturas digitais, validação de entrada e permissões corretas evitam que um registro financeiro seja adulterado.
- **Disponibilidade:** garante que sistemas, serviços e informações estejam acessíveis e funcionando quando usuários autorizados precisarem deles.
  - *Exemplo:* backups testados, redundância e limites de requisições ajudam a manter uma aplicação no ar mesmo sob falhas ou picos de uso.

---

## 2. Vulnerabilidades, Ameaças e Riscos

Embora usados juntos no dia a dia, esses três conceitos têm significados distintos:

- **Vulnerabilidade:** é uma fraqueza, falha de design, erro de implementação ou configuração incorreta em um sistema, processo ou pessoa que pode ser explorada.
  - *Exemplos comuns:* ausência de validação de entrada, permissões excessivas, credenciais expostas no código, dependências desatualizadas com falhas conhecidas.
- **Ameaça:** é qualquer evento, agente ou circunstância com potencial de explorar uma vulnerabilidade ou causar dano a um ativo.
  - *Exemplos:* atores mal-intencionados, scripts automatizados, engenharia social, erros humanos acidentais ou falhas de hardware.
- **Risco:** é a combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** que isso causaria ao negócio, aos dados ou às pessoas.
  - *Relação prática:* `Risco = Probabilidade × Impacto`. Uma vulnerabilidade grave em um ambiente isolado de laboratório tem risco diferente da mesma falha exposta na internet em produção.

---

## 3. Classificação de Impacto, Probabilidade e Severidade

Para priorizar correções de forma objetiva, o GuardAI avalia cada achado considerando:

- **Impacto:** o grau de dano caso a falha seja explorada, avaliado sobre a Tríade CIA (dados vazados, dados alterados, serviço indisponível), além de impactos operacionais ou legais (como LGPD).
  - *Níveis sugeridos:* Baixo, Médio, Alto, Crítico.
- **Probabilidade:** o quão provável é que a falha seja explorada no contexto atual (exige autenticação ou acesso local? está exposta publicamente? há pré-condições complexas?).
  - *Níveis sugeridos:* Baixa, Média, Alta.
- **Severidade:** a prioridade técnica e de risco resultante da análise conjunta entre impacto, probabilidade e contexto do ambiente (ex.: Baixa, Média, Alta ou Crítica).

---

## 4. Boas Práticas Defensivas

Boas práticas reduzem a superfície de ataque e aumentam a resiliência de aplicações e ambientes:

1. **Princípio do menor privilégio:** conceda a usuários, contas de serviço e aplicações apenas as permissões mínimas necessárias para cumprir sua função.
2. **Defesa em profundidade:** não dependa de uma única barreira. Combine múltiplas camadas de controle (autenticação, autorização, validação, segmentação de rede e logs).
3. **Validação e sanitização de entradas:** trate todo dado vindo de usuários, APIs externas ou arquivos como não confiável antes de processá-lo ou armazená-lo.
4. **Gestão de segredos e credenciais:** nunca salve chaves de API, tokens ou senhas em código-fonte ou repositórios públicos; use variáveis de ambiente ou cofres de segredos.
5. **Atualização contínua (Patch Management):** mantenha sistemas operacionais, bibliotecas e dependências atualizados para corrigir vulnerabilidades conhecidas.
6. **Logs, monitoramento e auditoria:** registre eventos relevantes de segurança (sem expor dados sensíveis nos logs) para detectar comportamentos anômalos e apoiar respostas a incidentes.
7. **Postura ética e escopo autorizado:** toda avaliação ou verificação de segurança deve ocorrer exclusivamente em ambientes próprios, laboratórios educacionais ou sistemas com autorização explícita e documentada.
