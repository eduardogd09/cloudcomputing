# Arquitetura Final Documentada

A arquitetura final da Mercantis segue a proposta TO-BE da entrega anterior, com uma solucao mais robusta e preparada para producao.

## Componentes previstos

- Route 53 para DNS.
- ACM para certificados TLS.
- CloudFront como CDN e ponto de entrada global.
- AWS Shield Standard para protecao DDoS basica automatica.
- AWS WAF para inspecao HTTP/HTTPS em camada 7.
- Application Load Balancer para distribuir trafego.
- Auto Scaling Group para elasticidade.
- EC2 em subnets privadas para a camada de aplicacao.
- RDS MariaDB/MySQL Multi-AZ para alta disponibilidade.
- Secrets Manager para credenciais.
- CloudWatch para metricas, logs e alarmes.
- CloudTrail para auditoria de chamadas de API.
- S3 para evidencias, logs, backups e assets.

## Diferencas em relacao ao MVP

No MVP, os servicos com maior custo ou complexidade ficam apenas documentados. Essa decisao reduz risco financeiro e mantem a entrega compativel com o prazo academico.

| Componente | MVP | Arquitetura final |
| --- | --- | --- |
| Entrada publica | EC2 publica | CloudFront + WAF + ALB |
| Aplicacao | EC2 unica com Docker | EC2 privadas em Auto Scaling |
| Banco | RDS privado Single-AZ | RDS Multi-AZ |
| CDN | Documentado | CloudFront |
| WAF | Documentado | AWS WAF ativo |
| Observabilidade | Basica | CloudWatch completo |
| Auditoria | Documentada | CloudTrail |

## Observacoes conceituais

- S3 nao fica dentro da VPC; e um servico gerenciado regional.
- Security Group e stateful e associado a recursos como EC2, RDS e ALB.
- WAF opera em camada 7 e complementa CloudFront e Shield.
- Shield Standard oferece protecao DDoS basica automatica.

