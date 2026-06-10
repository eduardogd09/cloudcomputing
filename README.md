# Mercantis MVP Cloud AWS

Este repositorio contem a primeira versao do MVP academico da Mercantis em AWS, usando Terraform para criar uma infraestrutura simples, segura e de baixo custo.

O MVP implementa uma EC2 publica executando uma aplicacao web em container Docker e um Amazon RDS MariaDB privado em subnets privadas. A arquitetura final documentada preve servicos adicionais como CloudFront, Shield, WAF, ALB, Auto Scaling, RDS Multi-AZ, CloudWatch, CloudTrail, S3, Route 53, ACM e Secrets Manager, mas eles nao sao ativados nesta etapa para controle de custo.

## Arquitetura do MVP

```text
Internet
  -> Internet Gateway
  -> Subnet publica
  -> EC2 t3.micro/t2.micro com Docker + Nginx
  -> Security Group da aplicacao
  -> RDS MariaDB privado em subnets privadas
```

Recursos principais:

- VPC dedicada `10.0.0.0/16`.
- Uma subnet publica para a EC2.
- Duas subnets privadas em AZs diferentes para o DB Subnet Group.
- Internet Gateway e rota publica.
- Route tables privadas sem rota direta para internet.
- Security Group da EC2 com HTTP publico e SSH opcional/restrito.
- Security Group do RDS permitindo MariaDB `3306` somente a partir do Security Group da EC2.
- RDS MariaDB privado com `publicly_accessible = false`.

## MVP versus arquitetura final

O MVP foi reduzido para evitar custo e complexidade desnecessarios. Nao sao criados NAT Gateway, Load Balancer, Auto Scaling, WAF, CloudFront ou RDS Multi-AZ. Esses componentes aparecem na documentacao como evolucao natural para um ambiente de producao.

## Pre-requisitos

- Terraform instalado.
- AWS CLI instalada e autenticada localmente.
- Permissoes AWS para criar VPC, EC2, IAM Instance Profile e RDS.
- Revisao humana do plano antes de qualquer criacao de recursos.

O provider AWS usa as credenciais locais ja configuradas pela AWS CLI. Nenhuma credencial AWS deve ser gravada neste repositorio.

## Uso

Entre no diretorio Terraform:

```bash
cd terraform
```

Formate e valide:

```bash
terraform fmt
terraform init
terraform validate
```

Gere um plano para revisao:

```bash
terraform plan
```

Crie os recursos somente apos revisao humana:

```bash
terraform apply
```

Descomissione apos liberacao:

```bash
terraform destroy
```

## Variaveis sensiveis

Defina a senha do banco sem versionar arquivos sensiveis:

```bash
export TF_VAR_db_password="senha-forte-aqui"
```

No PowerShell:

```powershell
$env:TF_VAR_db_password="senha-forte-aqui"
```

Copie `terraform.tfvars.example` para `terraform.tfvars` apenas localmente se preferir usar arquivo de variaveis. O arquivo real `terraform.tfvars` nao deve ser versionado.

## Aviso de custos

Este projeto prioriza recursos elegiveis ao AWS Free Tier sempre que possivel:

- EC2 `t3.micro` ou `t2.micro`.
- RDS `db.t3.micro` ou classe equivalente elegivel.
- RDS com 20 GB de armazenamento.
- Sem NAT Gateway, ALB, WAF ativo, CloudFront ativo, Auto Scaling ou Multi-AZ.

Free Tier depende da idade da conta, regiao, cotas e consumo acumulado. Revise o `terraform plan` antes de aplicar.

## Checklist antes do apply

- Confirmar que a conta AWS tem Free Tier disponivel.
- Confirmar a regiao desejada em `aws_region`.
- Definir `TF_VAR_db_password`.
- Revisar `admin_ip_cidr`.
- Usar `db_username` alfanumerico, por exemplo `mercantisadmin`, pois RDS MariaDB pode rejeitar underscore no usuario master.
- Manter `enable_ssh = false`, salvo necessidade real.
- Confirmar que nao ha NAT Gateway, ALB, WAF, CloudFront, Auto Scaling ou Multi-AZ no plano.
- Confirmar que o RDS esta privado e sem regra `0.0.0.0/0` na porta `3306`.

## Checklist de evidencias

- `terraform fmt`.
- `terraform init`.
- `terraform validate`.
- `terraform plan`.
- VPC, subnets, route tables e Internet Gateway no console AWS.
- Security Groups da EC2 e do RDS.
- EC2 publica criada.
- Docker/container rodando na EC2.
- Portal Mercantis acessivel via HTTP.
- RDS privado com `publicly_accessible = false`.
- Regra do RDS permitindo `3306` somente a partir do Security Group da EC2.
- `terraform destroy` apos liberacao para descomissionamento.

## Backend minimo real

A aplicacao pode evoluir do frontend estatico para um compose com:

- Nginx servindo o frontend na porta publica 80.
- FastAPI interno recebendo rotas `/api`.
- RDS MariaDB privado acessado somente pelo backend.

Arquivos principais:

- `app/docker-compose.yml`
- `app/nginx/default.conf`
- `app/frontend/`
- `app/backend/`
- `app/.env.example`

Crie o arquivo real `app/.env` somente na EC2, fora do Git:

```bash
DB_HOST=endpoint-privado-do-rds
DB_PORT=3306
DB_NAME=mercantisdb
DB_USER=mercantisadmin
DB_PASSWORD=replace-with-real-password-only-on-ec2
```

Nunca versionar `.env` nem colocar `DB_PASSWORD` no Terraform, `user_data` ou state.

## Deploy da aplicacao via SSM

Opcao recomendada, sem alterar infraestrutura:

1. Copiar a pasta `app/` para `/opt/mercantis/app` na EC2.
2. Criar `/opt/mercantis/app/.env` manualmente na EC2 com os dados do RDS.
3. Se Docker Compose estiver disponivel, executar:

```bash
cd /opt/mercantis/app
docker compose up -d --build
```

Na publicacao real da EC2, o plugin Docker Compose nao estava disponivel. Para evitar alterar infraestrutura, a aplicacao foi publicada com Docker puro:

- `mercantis-mvp`: Nginx publico na porta 80;
- `mercantis-api`: FastAPI interno, sem porta publica direta;
- rede Docker interna `mercantis-net`;
- `.env` real preservado somente em `/opt/mercantis/app/.env`.

O endpoint `http://18.231.252.1/api/health` foi validado publicamente e retornou:

```json
{"status":"ok","service":"mercantis-api"}
```

O backend usa TLS no PyMySQL para conectar ao RDS, pois o banco exige transporte seguro. O Nginx publica somente a porta 80 e encaminha `/api/` para o backend interno.

## Documentacao final

A documentacao final da Atividade Individual II esta em:

- `docs/documentacao-final-mercantis.md`
- `docs/checklist-entrega-final.md`

Esses arquivos foram preparados para revisao e conversao posterior em PDF ou DOCX.
