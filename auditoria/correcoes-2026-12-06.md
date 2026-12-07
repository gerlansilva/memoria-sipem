# Correções de 2026-12-06

Aplicadas por `scripts/corrigir_duplicados_autoria_2026-12-06.py` (lista completa em `correcoes-2026-12-06.csv`). Os nomes e afiliações originais foram preservados.

## Duplicados removidos (3)
- `I-2000-GT07-022`: mesmo trabalho de `I-2000-GT04-004` (listado também no GT07). Link do outro PDF em `alternateDrivePdf`.
- `II-2003-GT07-001`: mesmo trabalho de `II-2003-GT07-026`. O PDF de 001 era capa de seção; a conferência do Livro de Resumos (p.112) foi transferida para 026.
- `III-2006-GT05-013`: o próprio registro dizia ser a segunda captura de `III-2006-GT05-012`. Link do outro PDF em `alternateDrivePdf`.

## Autorias corrigidas (3)
- `VIIISIPEM-2021-GT15-382053`: removido o item `Desconhecido4211` (marcador de importação).
- `II-2003-GT04-015`: "Tânia Cristina B. Cabral e Roberto R. Baldino" separado em dois autores.
- `II-2003-GT07-018`: item com dois autores separados por «» dividido em dois.

## Código
- `assets/site.js`: "Instituto Federal de Mato Grosso do Sul" saía como IFMT; agora sai como IFMS.

## Pendente de decisão ou conferência no PDF
- `III-2006-GT01-005` e `III-2006-GT01-018` são o mesmo trabalho com listas de autores diferentes (seis autores contra duas; 018 traz "Versão com duas autoras"). Mantidos os dois até a conferência da errata.
- `autorias-para-conferir-no-pdf-2026-12-06.csv`: registros em que a lista de autoria contém instituição, título ou texto truncado (sobretudo VII SIPEM). Não foram alterados porque os autores corretos só aparecem no PDF.
- `pares-de-nomes-para-revisar-2026-12-06.csv`: pares de nomes parecidos que podem ser a mesma pessoa.
- `afiliacoes-nao-resolvidas-2026-12-06.csv`: afiliações sem IES identificada.
