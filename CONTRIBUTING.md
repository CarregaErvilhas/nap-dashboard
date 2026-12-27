# Contribuir para o Postos PT (`nap-dashboard`)

Obrigado por contribuíres. Não há CLA: manténs os direitos de autor do teu trabalho e assinas cada commit sob o Developer Certificate of Origin.

## Âmbito e regras

Lê [AGENTS.md](AGENTS.md) antes de editar. Em resumo:

- Edita os ficheiros fonte em `assets/site/`, nunca `site/` à mão. Depois de alterar `assets/site/`, `build_dashboard.py` ou `build_site.py`, regenera `site/` (`python3 scripts/build_site.py`) e inclui o resultado no commit.
- Não faças commit de ficheiros de dados intermédios em `data/` nem de dados do tracker PCVE.
- O submódulo `brand/` é gerido no repositório Brand; não o edites aqui.
- Português técnico em `pt-PT`: usa **tensão** (nunca «voltagem») e unidades `V`, `A`, `kW`.

## Assinar os commits (DCO)

Cada commit tem de incluir uma linha `Signed-off-by` (`git commit -s`), certificando o [Developer Certificate of Origin](DCO):

```sh
git commit -s -m "fix(site): preserve filter state on reload"
```

O nome e o email têm de coincidir com os do autor do commit. A CI (`dco.yml`) recusa PRs com commits sem assinatura.

## Verificações

Antes de abrir um PR, corre na raiz do repositório:

```sh
python3 scripts/ci_paths.py
python3 scripts/validate_site.py
python3 -m unittest discover -s tests
```

O workflow `pr-checks.yml` corre estas verificações em cada PR.

## Licença

O código próprio, templates e documentação estão sob [PolyForm Noncommercial 1.0.0](LICENSE). Dados e esquemas de terceiros mantêm as respetivas licenças (ver [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)).

## Revisão

Todas as alterações entram por PR revisto pelos CODEOWNERS. Os merges para `main` são apenas por squash ou rebase.
