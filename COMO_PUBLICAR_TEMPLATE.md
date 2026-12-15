# Como publicar este curso como repositório-template no GitHub

Guia de primeira vez. A ideia do **template**: você mantém um repositório "mestre" com o material; cada
aluno clica em **Use this template** e ganha uma cópia própria para trabalhar, sem mexer no seu.
É exatamente o fluxo que a aula de GitHub do Dia 1 ensina.

> **Recomendação:** deixe o repositório **privado**. O material (figuras da AnyLogic, conteúdo do
> treinamento) é para a turma matriculada, não para o público. Template funciona igual em privado.

## Antes de começar
- Tenha uma conta no GitHub e o **Git instalado** (teste no terminal: `git --version`).
- Esta pasta (`curso-patios-ferroviarios/`) já vem pronta: tem `.gitignore` e **não** inclui dados de
  cliente nem os PDFs protegidos — esses vão por fora (veja o README).

## Passo 1 — Criar o repositório no GitHub (pela web)
1. Acesse https://github.com/new
2. **Owner:** sua conta (ou a organização da Genoa, se for publicar lá).
3. **Repository name:** `curso-patios-ferroviarios`
4. Marque **Private**.
5. **NÃO** marque "Add a README" nem ".gitignore" (a pasta já tem os seus).
6. Clique **Create repository**. Deixe a página aberta — ela mostra a URL do repo.

## Passo 2 — Subir a pasta (pelo terminal)
Abra o terminal **dentro desta pasta** e rode, um comando por vez
(troque `SEU-USUARIO` pelo seu usuário ou pela org):

```bash
git init
git add .
git commit -m "Material inicial do curso de pátios ferroviários"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/curso-patios-ferroviarios.git
git push -u origin main
```

Se o GitHub pedir login, use seu usuário e um **Personal Access Token** como senha
(Settings → Developer settings → Personal access tokens → generate, escopo `repo`).
Atualize a página do repositório: os arquivos devem aparecer.

## Passo 3 — Marcar como template
1. No repositório, abra **Settings** (aba no topo).
2. Na primeira seção (General), marque a caixa **Template repository**.
3. Pronto. Agora aparece um botão verde **Use this template** na página inicial do repo.

## Passo 4 — Dar acesso à turma (repo privado)
Como é privado, os alunos precisam de acesso para usar o template:
- **Settings → Collaborators → Add people** e adicione cada aluno pelo usuário do GitHub; ou
- se o repo estiver numa **organização**, crie um *Team* com a turma e dê acesso de leitura.

## Passo 5 — O que o aluno faz (explique na aula)
1. Entra na página do repositório.
2. Clica em **Use this template → Create a new repository**.
3. Dá um nome (ex.: `patios-fulano`), escolhe **Private**, cria.
4. Clona a cópia dele e trabalha ali. O seu repositório-mestre fica intacto.

## Atualizar o material depois
Mudou uma aula? No seu terminal, dentro da pasta:

```bash
git add .
git commit -m "descreva a mudança"
git push
```

Quem já criou a cópia pelo template **não** recebe a atualização automática — o template é um
ponto de partida, não um espelho. Para a turma atual, avise as mudanças; a próxima turma já pega
a versão nova ao usar o template.

## Lembretes de conteúdo
- `.alp` e Action Charts do AnyLogic dão **conflito de merge** com facilidade — por isso cada aluno
  trabalha na própria cópia, e não todos no mesmo repo.
- Nunca faça `git add` de dados reais de cliente. O `.gitignore` já bloqueia `data/`, `dados_reais/`
  e a pasta da Rumo, mas confira antes do primeiro commit com `git status`.
