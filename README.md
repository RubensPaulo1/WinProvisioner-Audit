# WinProvisioner-Audit
Sistema automatizado de provisionamento de usuários Windows com auditoria, ID de execução, assinatura digital HMAC e dashboard web.

WinProvisioner-Audit

Sistema automatizado para criação e gerenciamento de usuários locais no Windows com foco em:

Auditoria completa

Segurança

Rastreabilidade

Assinatura digital de logs

Visualização via dashboard web

Projeto desenvolvido para demonstrar automação de sistema operacional, boas práticas de segurança e arquitetura auditável.

Python 3.10 ou superior


Como Utilizar
Configure o arquivo usuarios.json

Exemplo:

[
  {
    "username": "usuario_teste",
    "password": "Senha@123",
    "group": "Users"
  }
]

Em Windows em português, pode ser necessário usar:

"Usuários"

"Administradores"

Verifique com:

net localgroup
Execute o script principal

Abra o PowerShell como Administrador:

python main.py

Visualizar Auditoria
python dashboard.py

Acesse no navegador:

http://127.0.0.1:5000
