# Arquitetura MVP

O MVP Mercantis implementa uma arquitetura simples em AWS para demonstrar a migracao inicial de um portal web/e-commerce para cloud.

## Componentes

- VPC dedicada.
- Uma subnet publica para a EC2.
- Duas subnets privadas para o RDS MariaDB.
- Internet Gateway.
- Route table publica com rota para internet.
- Route tables privadas sem rota direta para internet.
- EC2 executando Docker.
- Container Nginx com pagina estatica do Portal Mercantis.
- RDS MariaDB privado.
- Security Groups por recurso.

## Fluxo

```text
Usuario
  -> Internet
  -> EC2 publica na porta 80
  -> Container Docker/Nginx

EC2
  -> Security Group da aplicacao
  -> RDS MariaDB privado na porta 3306
```

## Seguranca

O Security Group e um firewall virtual stateful associado ao recurso. Ele nao e firewall de subnet. No MVP:

- A EC2 aceita HTTP `80` da internet.
- SSH `22` e opcional e restrito por `admin_ip_cidr`.
- O RDS aceita MariaDB `3306` somente do Security Group da EC2.
- O RDS nao e publico.
- As subnets privadas do RDS nao possuem rota para Internet Gateway.

## Custo

O MVP prioriza Free Tier sempre que possivel. Por isso nao ativa NAT Gateway, ALB, Auto Scaling, WAF, CloudFront ou Multi-AZ.

