# Plano de Testes

## Validacao local do Terraform

1. Executar `terraform fmt`.
2. Executar `terraform init`.
3. Executar `terraform validate`.
4. Executar `terraform plan` somente apos revisao humana.

## Validacao da infraestrutura apos apply autorizado

1. Confirmar que a VPC `mercantis-mvp-vpc` foi criada.
2. Confirmar uma subnet publica e duas subnets privadas.
3. Confirmar que a subnet publica possui rota `0.0.0.0/0` para o Internet Gateway.
4. Confirmar que as route tables privadas nao possuem rota para Internet Gateway ou NAT Gateway.
5. Confirmar que a EC2 esta na subnet publica.
6. Confirmar que a EC2 possui IP publico.
7. Confirmar que a pagina Mercantis responde em `http://<ec2_public_dns>`.
8. Confirmar na EC2 que o container Docker `mercantis-mvp` esta em execucao.
9. Confirmar que o RDS esta em subnets privadas.
10. Confirmar que o RDS tem `publicly_accessible = false`.
11. Confirmar que o Security Group do RDS aceita `3306` somente do Security Group da EC2.
12. Confirmar que nao ha regra `3306` aberta para `0.0.0.0/0`.
13. Confirmar que SSH esta desabilitado ou restrito ao `admin_ip_cidr`.

## Testes de seguranca esperados

- Acesso HTTP ao portal deve funcionar pela internet.
- Acesso direto ao RDS pela internet deve falhar.
- O RDS deve ser alcancavel somente a partir da EC2, quando a aplicacao evoluir para usar banco.
- Security Groups devem ser descritos como firewalls stateful associados aos recursos.

## Descomissionamento

1. Registrar evidencias necessarias para a entrega.
2. Aguardar liberacao expressa para descomissionamento.
3. Executar `terraform destroy`.
4. Confirmar que EC2, RDS, VPC e recursos associados foram removidos.
