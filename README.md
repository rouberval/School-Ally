# School-Ally

Protótipo de uma agenda escolar semanal. A ferramenta lê um CSV com datas,
turmas e atividades e exibe, em ordem cronológica, os sete dias a partir
da data informada.

## Executar

Use Python 3.10 ou mais recente. O projeto usa apenas a biblioteca padrão.

```sh
python school_ally.py exemplo.csv --inicio 2026-12-07
```

O arquivo deve estar em UTF-8 e conter as colunas `data` (AAAA-MM-DD),
`turma` e `atividade`. O exemplo contém dados fictícios de turmas e atividades.
