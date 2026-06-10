# Mercantis | MVP Cloud AWS com Terraform

## Capa

**Titulo:** Mercantis — Documentacao do MVP Cloud AWS  
**Disciplina:** Cloud Computing  
**Instituicao:** ESPM  
**Autor:** Eduardo Davila  
**Data:** junho de 2026  
**Versao:** 1.0

## Sumario

1. Introducao  
2. Visao geral da Mercantis  
3. Relacao com a entrega TO-BE anterior  
4. Objetivos do MVP  
5. Escopo implementado no MVP  
6. Escopo nao implementado no MVP  
7. Arquitetura final proposta  
8. Diagrama da arquitetura final  
9. Arquitetura do MVP implementado  
10. Diagrama da arquitetura do MVP  
11. Infraestrutura como Codigo com Terraform  
12. Rede e segmentacao  
13. Camada de aplicacao  
14. Camada de dados  
15. Security Groups  
16. Seguranca da aplicacao  
17. Testes funcionais  
18. Testes de seguranca  
19. Evidencias de implantacao  
20. Controle de custos  
21. Limitacoes do MVP  
22. Estrategia de descomissionamento  
23. Conclusao  
24. Referencias

## 1. Introducao

Esta documentacao apresenta a Atividade Individual II do projeto Mercantis MVP Cloud AWS. O objetivo foi sair de uma proposta conceitual de migracao para nuvem e implementar um MVP real em AWS, usando Terraform, com foco em baixo custo, seguranca essencial e clareza arquitetural.

A Mercantis e tratada como um portal web/e-commerce ficticio. O MVP nao busca reproduzir uma plataforma completa de comercio eletronico, mas demonstrar os principais conceitos de Cloud Computing: provisionamento automatizado, rede segmentada, isolamento do banco de dados, aplicacao em container, controle de acesso por Security Groups e caminho de evolucao para uma arquitetura mais robusta.

## 2. Visao geral da Mercantis

A Mercantis representa um portal web com funcionalidades tipicas de e-commerce e servicos digitais:

- cadastro de usuarios;
- login;
- catalogo de produtos;
- carrinho;
- persistencia de dados em banco relacional;
- exposicao publica do portal para usuarios externos.

No MVP, a interface web foi criada para demonstrar esses fluxos de forma simples. A infraestrutura real provisionada inclui EC2 publica com Docker/Nginx e RDS MariaDB privado. Alem disso, o repositorio foi evoluido com um backend FastAPI minimo, publicado na EC2 via SSM com Docker puro, com endpoints `/api` e controles basicos contra SQL Injection, XSS e brute force.

## 3. Relacao com a entrega TO-BE anterior

A entrega anterior Move2Cloud TO-BE apresentou uma arquitetura final para migrar a Mercantis de um ambiente on-premises fragil para AWS. Essa arquitetura final previa tres camadas, VPC, subnets publicas e privadas, Application Load Balancer, Auto Scaling, RDS Multi-AZ, CloudFront, WAF, Shield, CloudWatch, CloudTrail, S3, IAM e boas praticas de seguranca.

Nesta nova etapa, o foco foi implementar um MVP real, simples e defensavel. A aplicacao e a infraestrutura foram reduzidas para evitar custos desnecessarios, mas mantiveram coerencia com a arquitetura final. Assim, recursos como WAF, CloudFront, ALB, Auto Scaling e RDS Multi-AZ sao documentados como evolucao, mas nao foram ativados no MVP.

A decisao tecnica foi manter a aplicacao enxuta, mas demonstrar conceitos cloud relevantes: acesso publico controlado, banco privado, segmentacao de rede, Security Groups restritivos, containerizacao e Infrastructure as Code.

## 4. Objetivos do MVP

Os objetivos principais do MVP foram:

- disponibilizar acesso ao portal pela internet;
- executar o frontend em container Docker;
- usar Amazon RDS MariaDB privado como camada de dados;
- demonstrar separacao entre camada publica e camada de dados;
- demonstrar Security Groups restritivos;
- evitar exposicao publica do banco;
- controlar custos usando recursos pequenos e evitando servicos pagos desnecessarios;
- documentar a evolucao para uma arquitetura final mais completa;
- preparar uma aplicacao com controles basicos contra XSS, SQL Injection e brute force.

## 5. Escopo implementado no MVP

O MVP implementado com Terraform contem:

- provider AWS com regiao padrao `sa-east-1`;
- VPC dedicada com CIDR `10.0.0.0/16`;
- uma subnet publica para a EC2;
- duas subnets privadas em AZs diferentes para o RDS e o DB Subnet Group;
- Internet Gateway;
- route table publica com rota `0.0.0.0/0` para o Internet Gateway;
- route tables privadas sem rota direta para Internet Gateway ou NAT Gateway;
- EC2 publica `t3.micro`;
- Docker e Nginx na EC2;
- IMDSv2 obrigatorio na EC2;
- RDS MariaDB `db.t3.micro`;
- RDS privado, com `publicly_accessible = false`;
- RDS criptografado em repouso, com `storage_encrypted = true`;
- RDS `multi_az = false` para controle de custo;
- `backup_retention_period = 1`;
- `skip_final_snapshot = true` para facilitar o descomissionamento academico;
- Security Group da EC2 permitindo HTTP 80 publico;
- SSH desabilitado por padrao, com regra opcional restrita por variavel;
- Security Group do RDS permitindo TCP 3306 somente a partir do Security Group da EC2;
- outputs para IP publico da EC2, DNS publico da EC2, URL da aplicacao e endpoint do RDS sem credenciais.

O Terraform foi aplicado com sucesso e retornou:

```text
Resources: 19 added, 0 changed, 0 destroyed.
```

Na aplicacao, o repositorio contem:

- frontend web da Mercantis;
- Nginx expondo porta 80;
- backend FastAPI minimo publicado na EC2;
- Nginx configurado para encaminhar `/api/` para o backend interno;
- backend em container Docker separado, sem porta publica direta;
- backend conectando ao RDS MariaDB usando variaveis de ambiente locais preservadas em `/opt/mercantis/app/.env`;
- conexao TLS no PyMySQL para atender ao requisito de transporte seguro do RDS;
- carrinho local no navegador;
- cadastro e login via API;
- produtos retornados do banco;
- busca de produtos com query parametrizada;
- senhas armazenadas com hash bcrypt;
- bloqueio de login em memoria por IP + e-mail;
- headers de seguranca no Nginx.

Observacao importante: a infraestrutura AWS ja foi criada. A aplicacao com Nginx e backend FastAPI foi publicada na EC2 via SSM. O comando `docker compose up -d --build` foi tentado, mas a EC2 nao possuia o plugin Docker Compose. Para evitar mudancas de infraestrutura, a publicacao final foi realizada com Docker puro, criando os containers `mercantis-mvp` e `mercantis-api` na rede interna `mercantis-net`. O arquivo `.env` real permaneceu somente na EC2 e nao teve seu conteudo exposto.

## 6. Escopo nao implementado no MVP

Os itens abaixo nao foram ativados no MVP por controle de custo, prazo e simplicidade academica:

- AWS WAF;
- CloudFront;
- Application Load Balancer;
- Auto Scaling Group;
- NAT Gateway;
- RDS Multi-AZ;
- Route 53;
- ACM;
- Secrets Manager;
- SSM Parameter Store para segredos;
- GuardDuty;
- AWS Config;
- CloudTrail avancado;
- CloudWatch Logs e alarmes avancados;
- VPC Flow Logs;
- dominio proprio e HTTPS publico.

Esses recursos fazem parte da arquitetura final documentada. Eles nao devem ser interpretados como implementados no MVP.

## 7. Arquitetura final proposta

A arquitetura final ideal para a Mercantis seguiria o fluxo:

```text
Usuario
  -> Route 53
  -> CloudFront
  -> AWS Shield Standard / AWS WAF
  -> Application Load Balancer
  -> camada de aplicacao escalavel
  -> RDS Multi-AZ privado
  -> observabilidade, auditoria e governanca
```

### 7.1 Camada de apresentacao

A camada de apresentacao usaria Route 53 para DNS, CloudFront como CDN e ACM para certificados TLS. O CloudFront reduziria latencia e ajudaria a proteger a origem, servindo conteudo estatico em borda e encaminhando chamadas dinamicas para a origem.

### 7.2 Camada de aplicacao

A camada de aplicacao usaria ALB e instancias EC2 ou containers em multiplas AZs. O Auto Scaling Group ajustaria capacidade conforme carga. Em uma evolucao mais madura, o backend poderia ser movido para ECS ou outra plataforma gerenciada de containers.

### 7.3 Camada de dados

A camada de dados usaria RDS MariaDB/MySQL privado com Multi-AZ, backups automatizados, snapshots e possivel restauracao point-in-time. O acesso ao banco continuaria restrito a recursos da camada de aplicacao.

### 7.4 Seguranca e borda

AWS WAF atuaria na camada 7 para HTTP/HTTPS, com regras contra OWASP Top 10, rate limiting e filtros para ataques comuns. AWS Shield Standard forneceria protecao DDoS basica automatica. Security Groups continuariam fazendo controle stateful por recurso.

### 7.5 Observabilidade e auditoria

CloudWatch Logs e alarmes seriam usados para metricas de aplicacao, infraestrutura e banco. CloudTrail registraria chamadas de API da conta AWS. VPC Flow Logs ajudariam em analise de trafego. GuardDuty e AWS Config poderiam ser adicionados como evolucao de seguranca e governanca.

## 8. Diagrama da arquitetura final

[Inserir aqui o diagrama da arquitetura final]

Descricao para desenho no Draw.io:

- Usuario externo acessa o dominio da Mercantis.
- Route 53 resolve o dominio para CloudFront.
- CloudFront atua como ponto de entrada global.
- AWS Shield Standard protege contra DDoS basico automaticamente.
- AWS WAF fica associado ao CloudFront ou ao ALB, aplicando regras de camada 7.
- ALB fica em subnets publicas em pelo menos duas AZs.
- Instancias EC2 ou containers ficam em subnets privadas de aplicacao.
- RDS Multi-AZ fica em subnets privadas de dados.
- S3 privado armazena logs, assets ou evidencias, sem ficar dentro da VPC.
- CloudWatch coleta metricas, logs e alarmes.
- CloudTrail registra auditoria da conta.
- Secrets Manager armazena credenciais.

## 9. Arquitetura do MVP implementado

O MVP implementado segue o fluxo:

```text
Usuario
  -> Internet
  -> Internet Gateway
  -> subnet publica
  -> EC2 t3.micro com Docker/Nginx
  -> Security Group da aplicacao
  -> RDS MariaDB db.t3.micro em subnets privadas
```

Com a evolucao de aplicacao preparada no repositorio, o fluxo interno da EC2 fica:

```text
Nginx porta 80
  -> frontend estatico
  -> /api/*
  -> backend FastAPI interno sem porta publica direta
  -> RDS MariaDB privado
```

| Componente | Servico AWS / tecnologia | Implementado? | Justificativa | Observacao de custo |
|---|---|---:|---|---|
| VPC dedicada | Amazon VPC | Sim | Isolar recursos do MVP | Sem custo direto relevante |
| Subnet publica | VPC Subnet | Sim | Hospedar EC2 acessivel pela internet | Sem custo direto |
| Subnets privadas | VPC Subnet | Sim | Hospedar RDS sem exposicao publica | Sem custo direto |
| Internet Gateway | VPC IGW | Sim | Permitir entrada HTTP para EC2 publica | Sem custo direto relevante |
| Route table publica | VPC Route Table | Sim | Rota `0.0.0.0/0` para IGW | Sem custo direto |
| EC2 | Amazon EC2 `t3.micro` | Sim | Executar Docker/Nginx | Pode gerar custo se Free Tier nao cobrir |
| Nginx | Container Docker | Sim | Servir frontend e preparar proxy `/api` | Usa EC2 existente |
| Backend FastAPI | Container Docker | Sim | API minima real para cadastro, login e produtos | Usa EC2 existente |
| RDS MariaDB | Amazon RDS `db.t3.micro` | Sim | Banco privado gerenciado | Pode gerar custo enquanto ativo |
| Security Groups | Amazon EC2 SG | Sim | Controle stateful de acesso | Sem custo direto |
| NAT Gateway | AWS NAT Gateway | Nao | Evitado no MVP | Evita custo recorrente |
| ALB | Application Load Balancer | Nao | Documentado para arquitetura final | Evita custo recorrente |
| WAF | AWS WAF | Nao | Documentado para arquitetura final | Evita custo por regras/requisicoes |
| CloudFront | Amazon CloudFront | Nao | Documentado para arquitetura final | Evita custo e complexidade |
| Auto Scaling | EC2 ASG | Nao | Documentado para arquitetura final | Evita complexidade no MVP |
| RDS Multi-AZ | Amazon RDS | Nao | Documentado para producao | Evita custo adicional |

## 10. Diagrama da arquitetura do MVP

[Inserir aqui o diagrama da arquitetura do MVP]

Descricao para desenho no Draw.io:

- Usuario externo acessa `http://IP_PUBLICO_EC2`.
- Trafego HTTP entra pela internet.
- Internet Gateway conecta a VPC a internet.
- Subnet publica contem uma EC2 `t3.micro`.
- Security Group da EC2 libera entrada TCP 80 de `0.0.0.0/0`.
- EC2 executa Docker.
- Container Nginx serve o frontend.
- Na evolucao preparada, Nginx encaminha `/api/` para container FastAPI interno.
- FastAPI acessa RDS MariaDB pela porta 3306.
- RDS fica em duas subnets privadas no DB Subnet Group.
- Security Group do RDS libera TCP 3306 somente do Security Group da EC2.
- Nao desenhar NAT Gateway, ALB, CloudFront, WAF ou Auto Scaling no MVP.

## 11. Infraestrutura como Codigo com Terraform

Terraform foi usado como Infrastructure as Code para tornar a infraestrutura repetivel, rastreavel e versionavel. A estrutura principal inclui:

- `versions.tf`;
- `provider.tf`;
- `variables.tf`;
- `locals.tf`;
- `vpc.tf`;
- `subnets.tf`;
- `routes.tf`;
- `security_groups.tf`;
- `ec2.tf`;
- `rds.tf`;
- `outputs.tf`;
- `terraform.tfvars.example`;
- `user_data.sh`.

Comandos utilizados:

```bash
terraform fmt
terraform init
terraform validate
terraform plan
terraform apply -auto-approve=false
```

Resultado do apply:

```text
Resources: 19 added, 0 changed, 0 destroyed.
```

O arquivo `terraform.tfvars` real nao deve ser versionado. Ele pode conter valores sensiveis, como senha do banco. O repositorio deve manter apenas `terraform.tfvars.example`, sem segredos reais.

## 12. Rede e segmentacao

A rede usa uma VPC dedicada em `sa-east-1`, com CIDR `10.0.0.0/16`. A EC2 fica na subnet publica. O RDS fica em subnets privadas, sem rota direta para Internet Gateway. O MVP nao usa NAT Gateway para reduzir custo.

| Subnet | Tipo | Funcao | Exposicao a internet |
|---|---|---|---|
| `10.0.1.0/24` | Publica | Hospedar EC2 web | Possui rota para Internet Gateway |
| `10.0.21.0/24` | Privada | RDS/DB Subnet Group AZ A | Sem rota direta para internet |
| `10.0.22.0/24` | Privada | RDS/DB Subnet Group AZ B | Sem rota direta para internet |

## 13. Camada de aplicacao

A camada de aplicacao do MVP usa uma EC2 `t3.micro` em subnet publica. A instancia recebe IP publico, executa Docker e publica o portal via Nginx na porta 80.

O frontend web da Mercantis foi criado com HTML, CSS e JavaScript. Ele possui telas de cadastro, login, catalogo, carrinho e status de seguranca.

No repositorio, tambem foi implementado um backend FastAPI minimo. O `docker-compose.yml` permanece como estrutura/opcao local de orquestracao, mas a publicacao real na EC2 foi feita com Docker puro porque o plugin Docker Compose nao estava instalado na instancia. Na EC2, os containers ativos sao:

- `mercantis-mvp`: Nginx, expondo publicamente somente `80:80`;
- `mercantis-api`: FastAPI interno, acessivel apenas pela rede Docker interna.

O Nginx esta configurado para encaminhar `/api/` para `http://backend:8000`. A rede Docker interna usada no deploy foi `mercantis-net`. O endpoint publico `http://18.231.252.1/api/health` foi validado e retornou:

```json
{"status":"ok","service":"mercantis-api"}
```

O arquivo `.env` real existe apenas na EC2 em `/opt/mercantis/app/.env`, fora do Git, e seu conteudo nao foi impresso. O backend usa TLS no PyMySQL para conectar ao RDS, pois o banco exige transporte seguro.

## 14. Camada de dados

O banco do MVP e um Amazon RDS MariaDB `db.t3.micro`. Ele foi configurado com:

- `publicly_accessible = false`;
- subnets privadas via DB Subnet Group;
- `storage_encrypted = true`;
- `multi_az = false`;
- `backup_retention_period = 1`;
- `skip_final_snapshot = true`;
- Security Group permitindo 3306 somente da EC2.

O uso de `multi_az = false` e uma decisao de custo para o MVP. Em producao, a recomendacao seria ativar Multi-AZ. O uso de `skip_final_snapshot = true` facilita o descomissionamento academico, mas em producao seria recomendado `skip_final_snapshot = false` com snapshot final.

## 15. Security Groups

Security Groups sao firewalls virtuais stateful associados a recursos como EC2 e RDS. Eles nao sao firewalls de subnet. Como sao stateful, respostas a conexoes permitidas sao automaticamente aceitas.

| Nome do SG | Recurso associado | Tipo de regra | Protocolo | Porta | Origem/Destino | Justificativa |
|---|---|---|---|---:|---|---|
| `mercantis-mvp-sg-ec2-web` | EC2 web | Inbound | TCP | 80 | `0.0.0.0/0` | Permitir acesso HTTP publico ao MVP |
| `mercantis-mvp-sg-ec2-web` | EC2 web | Inbound opcional | TCP | 22 | `admin_ip_cidr` se `enable_ssh = true` | Acesso administrativo restrito; desabilitado por padrao |
| `mercantis-mvp-sg-ec2-web` | EC2 web | Egress | Todos | Todos | `0.0.0.0/0` | Permitir bootstrap, Docker e comunicacao externa necessaria |
| `mercantis-mvp-sg-rds-mariadb` | RDS MariaDB | Inbound | TCP | 3306 | Security Group da EC2 | Permitir acesso ao banco apenas pela aplicacao |

O Security Group do RDS nao possui regra de entrada 3306 para `0.0.0.0/0`.

## 16. Seguranca da aplicacao

### 16.1 Mitigacao de SQL Injection

O backend FastAPI publicado na EC2 usa PyMySQL com queries parametrizadas. Cadastro, login e busca de produtos usam placeholders `%s`, e os valores de usuario sao passados separadamente. Nao ha endpoint que aceite SQL bruto. A conexao com o RDS usa TLS.

Exemplos de controles:

- cadastro insere `name`, `email` e `password_hash` com parametros;
- login busca usuario por e-mail com parametro;
- busca usa `LIKE` parametrizado;
- erros de banco retornam mensagens controladas, sem stack trace para o usuario.

### 16.2 Mitigacao de XSS

O backend retorna JSON. O frontend renderiza mensagens e dados da API usando `textContent` e criacao segura de elementos DOM. Nao ha uso de `innerHTML` com dados de usuario ou da API.

O Nginx tambem foi configurado com headers:

- `Content-Security-Policy`;
- `X-Content-Type-Options: nosniff`;
- `X-Frame-Options: DENY`;
- `Referrer-Policy: no-referrer`.

### 16.3 Mitigacao de brute force

O backend possui controle em memoria por combinacao IP + e-mail. Apos 5 tentativas invalidas, o login e bloqueado por 60 segundos. Durante o bloqueio, a API retorna HTTP 429. Apos login bem-sucedido, o contador e limpo.

### 16.4 Limitacoes

- O backend FastAPI foi publicado na EC2, mas continua sendo um MVP sem garantias de alta disponibilidade ou operacao de producao.
- O rate limit e em memoria e nao distribuido.
- Reiniciar o container limpa os contadores.
- Nao ha WAF ativo.
- Logs nao estao centralizados.
- Segredos sao configurados manualmente em `.env` na EC2.
- Producao exigiria Secrets Manager, CloudWatch Logs, WAF, ALB, CloudFront, HTTPS e politicas mais robustas.

## 17. Testes funcionais

| Teste | Procedimento | Resultado esperado | Evidencia |
|---|---|---|---|
| Acesso ao portal | Abrir URL publica da EC2 | Portal Mercantis carregado | Print do navegador |
| Cadastro | Preencher nome, e-mail e senha | Cadastro realizado ou mensagem controlada | Print da tela |
| Login | Entrar com usuario cadastrado | Login realizado ou erro controlado | Print da tela |
| Catalogo | Abrir catalogo | Produtos carregados | Print da tela |
| Busca | Pesquisar produto | Lista filtrada sem erro tecnico | Print da tela |
| Carrinho | Adicionar produto e limpar carrinho | Total atualizado corretamente | Print da tela |
| Health check | Acessar `http://18.231.252.1/api/health` | JSON com `status: ok` e `service: mercantis-api` | Print ou curl |

## 18. Testes de seguranca

| Teste | Procedimento | Resultado esperado | Evidencia |
|---|---|---|---|
| XSS | Cadastrar nome `<script>alert(1)</script>` | Nenhum alerta executado; entrada tratada como texto ou rejeitada de forma segura | Print |
| SQL Injection no login | Usar e-mail `' OR '1'='1` | `Credenciais invalidas`, sem login e sem erro SQL | Print ou resposta HTTP |
| SQL Injection na busca | Buscar por `' OR '1'='1` | Payload tratado como texto comum | Print |
| Brute force | Errar login 5 vezes | Bloqueio por 60 segundos e HTTP 429 | Print ou curl |
| RDS publico | Verificar RDS no console AWS | Public access = No | Print |
| SG do RDS | Ver regra 3306 | Origem apenas SG da EC2 | Print |

## 19. Evidencias de implantacao

| Evidencia | Descricao | Status | Observacao |
|---|---|---|---|
| Terraform apply | Saida com `19 added` | A preencher | Nao incluir segredos |
| Terraform output | IP/DNS da EC2 e endpoint RDS sem credenciais | A preencher | Nao exibir senha |
| Aplicacao no navegador | Portal aberto por HTTP | A preencher | URL publica da EC2 |
| EC2 running | Instancia em execucao | A preencher | Console EC2 |
| RDS available | Banco disponivel | A preencher | Console RDS |
| RDS Public access = No | Banco sem acesso publico | A preencher | Console RDS |
| SG da EC2 | HTTP 80 publico | A preencher | Console EC2 |
| SG do RDS | 3306 somente do SG da EC2 | A preencher | Console EC2/RDS |
| VPC | VPC Mercantis criada | A preencher | Console VPC |
| Subnets | Subnet publica e privadas | A preencher | Console VPC |
| Route table | Rota publica para IGW | A preencher | Console VPC |
| Internet Gateway | IGW associado a VPC | A preencher | Console VPC |
| Ausencia de NAT Gateway | Confirmar que nao foi criado | A preencher | Console VPC |
| Ausencia de ALB | Confirmar que nao foi criado | A preencher | Console EC2 |
| Ausencia de WAF | Confirmar que nao foi criado | A preencher | Console WAF |
| Ausencia de CloudFront | Confirmar que nao foi criado | A preencher | Console CloudFront |
| Ausencia de Auto Scaling | Confirmar que nao foi criado | A preencher | Console EC2 |

## 20. Controle de custos

As escolhas do MVP priorizam baixo custo:

- EC2 `t3.micro`;
- RDS `db.t3.micro`;
- 20 GB de armazenamento RDS;
- sem NAT Gateway;
- sem ALB;
- sem WAF;
- sem CloudFront;
- sem Auto Scaling;
- sem RDS Multi-AZ;
- sem dominio publico ou certificado ACM.

Mesmo com recursos pequenos, o RDS pode gerar custo enquanto existir. O ambiente deve permanecer ativo somente durante a janela de avaliacao e deve ser destruido apos autorizacao.

## 21. Limitacoes do MVP

- Apenas uma EC2;
- sem alta disponibilidade real;
- sem balanceador de carga;
- sem Auto Scaling;
- sem WAF ativo;
- sem CDN;
- banco sem Multi-AZ;
- segredos nao gerenciados por Secrets Manager;
- logs limitados;
- sem dominio proprio;
- sem HTTPS publico;
- backend FastAPI publicado com Docker puro na EC2, sem Docker Compose em execucao.

## 22. Estrategia de descomissionamento

Apos avaliacao e liberacao para descomissionamento, executar manualmente:

```bash
terraform destroy -auto-approve=false
```

Depois do destroy, validar a remocao de:

- EC2;
- RDS;
- DB Subnet Group;
- VPC;
- subnets;
- route tables;
- Internet Gateway;
- Security Groups;
- IAM Role e Instance Profile criados para a EC2.

O MVP usa `skip_final_snapshot = true` para facilitar o encerramento academico. Em producao, seria recomendado criar snapshot final antes de remover o banco.

## 23. Conclusao

O MVP Mercantis demonstra uma migracao inicial para AWS com foco em seguranca essencial e controle de custo. A solucao entrega acesso publico ao portal, separacao entre camada publica e dados, banco privado, Security Groups restritivos, Docker, Terraform e uma aplicacao com backend FastAPI publicado internamente para controles contra XSS, SQL Injection e brute force.

A arquitetura implementada nao busca ser uma solucao de producao completa. Ela serve como prova pratica dos conceitos cloud e como ponte para a arquitetura final, que incluiria WAF, CloudFront, ALB, Auto Scaling, RDS Multi-AZ, observabilidade centralizada, auditoria e gestao segura de segredos.

## 24. Referencias

- AWS. AWS Well-Architected Framework. https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html
- AWS. Security Groups for your VPC. https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security-groups.html
- AWS. Security in Amazon RDS. https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html
- AWS. AWS WAF Developer Guide. https://docs.aws.amazon.com/waf/latest/developerguide/
- AWS. AWS Shield Developer Guide. https://docs.aws.amazon.com/waf/latest/developerguide/ddos-overview.html
- HashiCorp. Terraform Documentation. https://developer.hashicorp.com/terraform/docs
- OWASP. OWASP Top 10. https://owasp.org/www-project-top-ten/
- OWASP. SQL Injection Prevention Cheat Sheet. https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- OWASP. Cross Site Scripting Prevention Cheat Sheet. https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html
- OWASP. Authentication Cheat Sheet. https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
