# Seguranca da Aplicacao

## SQL Injection

O backend FastAPI usa PyMySQL com queries parametrizadas para toda entrada externa. E-mail, cadastro e busca de produtos sao enviados ao banco como valores, nao como trechos de SQL. O MVP nao possui endpoint que aceite SQL bruto e nao concatena dados do usuario em comandos SQL.

## XSS

O backend retorna JSON, nao HTML gerado com dados de usuario. O frontend renderiza mensagens, produtos e entradas de teste com `textContent` e criacao segura de nos DOM. O Nginx adiciona headers de seguranca, incluindo Content-Security-Policy, X-Content-Type-Options, X-Frame-Options e Referrer-Policy.

## Brute Force

O login possui bloqueio temporario em memoria no backend. A chave do controle combina IP de origem e e-mail. Apos 5 tentativas invalidas, novas tentativas sao bloqueadas por 60 segundos com HTTP 429. Em sucesso, o contador e limpo.

## Isolamento do RDS

O RDS MariaDB permanece privado, sem acesso publico, e o Security Group do banco aceita porta 3306 somente a partir do Security Group da EC2. O frontend nunca conecta diretamente ao RDS; somente o backend interno acessa o banco.

## Limitacoes do MVP

- O rate limit e local em memoria; reiniciar o container limpa os contadores.
- Nao ha backend distribuido nem armazenamento centralizado de tentativas.
- Nao ha WAF ativo no MVP por controle de custo.
- Segredos ficam em `.env` local na EC2, fora do Git.

## Controles Esperados em Producao

Em producao, complementar com AWS WAF, rate limiting distribuido, CloudWatch Logs, CloudTrail, Secrets Manager, ALB, CloudFront e AWS Shield.
