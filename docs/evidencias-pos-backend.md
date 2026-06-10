# Evidencias Pos-Backend

## Aplicacao

- Portal aberto no navegador.
- `GET http://18.231.252.1/api/health` retornando `{"status":"ok","service":"mercantis-api"}`.
- Cadastro realizado com sucesso.
- Login realizado com usuario cadastrado.
- Catalogo carregado via API.
- Busca de produtos via API.
- Carrinho funcionando localmente.
- `docker ps` mostrando `mercantis-mvp` e `mercantis-api`.
- `mercantis-mvp` expondo somente a porta publica 80.
- `mercantis-api` sem porta publica direta.

## Seguranca

- Teste XSS sem execucao de script.
- Teste SQL Injection no login sem erro SQL.
- Teste SQL Injection na busca tratado como texto.
- Brute force bloqueando apos 5 falhas.
- Headers de seguranca no Nginx.
- Backend conectando ao RDS com TLS via PyMySQL.
- `.env` real preservado apenas em `/opt/mercantis/app/.env`, sem exposicao de conteudo.

## AWS

- RDS sem public access.
- Security Group do RDS com 3306 somente da EC2.
- EC2 expondo somente HTTP 80 para o MVP.
- Ausencia de NAT Gateway, ALB, WAF, CloudFront e Auto Scaling no MVP.

## Observacao de Deploy

O `docker compose up -d --build` foi tentado, mas a EC2 nao possuia o plugin Docker Compose. Para evitar alteracoes de infraestrutura, o deploy final foi realizado com Docker puro, mantendo a rede interna `mercantis-net` e os containers `mercantis-mvp` e `mercantis-api`.
