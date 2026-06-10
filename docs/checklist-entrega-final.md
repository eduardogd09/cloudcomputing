# Checklist da Entrega Final Mercantis

## Documentacao

- [ ] Revisar `docs/documentacao-final-mercantis.md`.
- [ ] Inserir diagrama da arquitetura final.
- [ ] Inserir diagrama da arquitetura do MVP.
- [ ] Converter Markdown para PDF ou DOCX.
- [ ] Conferir que nenhum segredo aparece na documentacao.
- [ ] Conferir que WAF, CloudFront, ALB, Auto Scaling e RDS Multi-AZ estao descritos como evolucao, nao como implementados.

## Evidencias AWS

- [ ] Print do `terraform apply` concluido.
- [ ] Print do `terraform output`.
- [ ] Print da aplicacao no navegador.
- [ ] Print da EC2 em estado `running`.
- [ ] Print do RDS em estado `available`.
- [ ] Print do RDS com `Public access = No`.
- [ ] Print do Security Group da EC2.
- [ ] Print do Security Group do RDS com 3306 somente do SG da EC2.
- [ ] Print da VPC.
- [ ] Print das subnets.
- [ ] Print da route table publica.
- [ ] Print do Internet Gateway.
- [ ] Print evidenciando ausencia de NAT Gateway.
- [ ] Print evidenciando ausencia de ALB.
- [ ] Print evidenciando ausencia de WAF.
- [ ] Print evidenciando ausencia de CloudFront.
- [ ] Print evidenciando ausencia de Auto Scaling.

## Evidencias da Aplicacao

- [ ] Portal Mercantis aberto por HTTP.
- [ ] Cadastro funcionando ou mensagem controlada.
- [ ] Login funcionando ou mensagem controlada.
- [ ] Catalogo carregado.
- [ ] Carrinho funcionando.
- [ ] Teste XSS sem execucao de script.
- [ ] Teste SQL Injection no login sem erro SQL.
- [ ] Teste SQL Injection na busca sem erro tecnico.
- [ ] Teste brute force com bloqueio apos 5 falhas.
- [ ] Health check `/api/health`, caso backend FastAPI tenha sido publicado.

## Revisao de Seguranca

- [ ] RDS privado confirmado.
- [ ] RDS criptografado confirmado.
- [ ] RDS sem Multi-AZ por controle de custo.
- [ ] Security Group do RDS sem origem `0.0.0.0/0`.
- [ ] SSH desabilitado ou restrito.
- [ ] `.env` real fora do Git.
- [ ] `terraform.tfvars` fora do Git.
- [ ] Nenhuma senha real em prints ou arquivos.

## Descomissionamento

- [ ] Aguardar liberacao para descomissionamento.
- [ ] Executar `terraform destroy -auto-approve=false`.
- [ ] Confirmar remocao de EC2, RDS, VPC, subnets e Security Groups.
- [ ] Guardar evidencias finais se solicitado.
