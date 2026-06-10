# Testes de Seguranca

## XSS

1. Abrir o portal.
2. Cadastrar nome: `<script>alert(1)</script>`.
3. Esperado: nenhum alerta executa; a entrada aparece como texto ou a mensagem permanece controlada.

## SQL Injection

### Login

1. Tentar login com e-mail: `' OR '1'='1`.
2. Informar qualquer senha.
3. Esperado: resposta controlada `Credenciais invalidas`, sem login e sem erro SQL.

### Busca

1. Buscar produtos com: `' OR '1'='1`.
2. Esperado: payload tratado como texto comum, sem erro tecnico.

## Brute Force

1. Errar login 5 vezes com o mesmo e-mail.
2. Esperado: bloqueio temporario por 60 segundos.
3. Esperado tecnicamente: HTTP 429 em novas tentativas durante o bloqueio.

## RDS

1. Confirmar no console AWS que o RDS esta com public access desativado.
2. Confirmar que o Security Group do RDS aceita 3306 somente do Security Group da EC2.
3. Confirmar ausencia de regra 3306 para `0.0.0.0/0`.
