# UI Optical Precision

![Versão](https://img.shields.io/badge/vers%C3%A3o-1.0.0-blue)
![Agent Skills](https://img.shields.io/badge/padr%C3%A3o-Agent%20Skills-black)
![CSS](https://img.shields.io/badge/foco-UI%20%26%20CSS-663399)
![Python](https://img.shields.io/badge/calculadora-Python%203-3776AB)
![Licença](https://img.shields.io/badge/licen%C3%A7a-MIT-green)

Uma skill multiplataforma para agentes de inteligência artificial que melhora o alinhamento óptico, o espaçamento e a geometria de interfaces web por meio de raciocínio matemático e validação visual.

Desenvolvida inicialmente para o Codex, segue o padrão aberto [Agent Skills](https://agentskills.io/) e pode ser utilizada por outros agentes compatíveis com `SKILL.md`.

## Por que esta skill existe?

Espaçamentos iguais no CSS nem sempre parecem iguais visualmente. Cantos arredondados, limites dos ícones e o formato visível dos textos podem fazer componentes matematicamente alinhados parecerem desequilibrados.

A UI Optical Precision ajuda agentes de IA a diagnosticar essas diferenças e realizar correções pontuais sem redesenhar toda a interface.

## Funcionalidades

- Alinhamento óptico e posicionamento concêntrico de ícones em componentes com formato de cápsula.
- Cálculo do raio efetivo e da compensação de espaçamento baseada na geometria.
- Espaçamentos adaptados a componentes com texto, ícones à esquerda, à direita ou em ambas as extremidades.
- Auditoria visual de botões, badges, chips, abas e componentes compartilhados de design systems.
- Validação de responsividade, acessibilidade e interfaces com direção da direita para a esquerda (RTL).
- Demonstração independente em HTML e calculadora opcional em Python, sem dependências externas.

## Como funciona?

Em um botão simétrico com 40 px de altura, o raio efetivo é de 20 px. Um ícone circular de 24 px deve ficar a 8 px da extremidade externa, na ausência de borda. A largura média da área retirada pelos dois cantos é de aproximadamente 4,29 px, que pode ser avaliada como compensação adicional no lado do texto.

A área retirada de cada canto é calculada por `r² × (1 − π/4)`. Em uma cápsula simétrica completa, a compensação média correspondente é `r × (1 − π/4)`.

Esses cálculos são um ponto de partida, não uma regra universal da percepção visual. A skill orienta o agente a inspecionar o componente renderizado, comparar os resultados e preservar o design existente quando não houver um problema demonstrável.

Abra a [demonstração HTML](assets/pill-example.html) no navegador ou consulte a [referência de geometria](references/geometry.md).

## Compatibilidade

A mesma pasta da skill pode ser utilizada nos ambientes abaixo. Os caminhos são exemplos de instalação no projeto, relativos à sua raiz, salvo quando indicado.

| Plataforma | Modo de utilização | Diretório de skills |
| --- | --- | --- |
| [OpenAI Codex](https://developers.openai.com/codex/skills) | Agent Skills | `.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | Agent Skills | `.claude/skills/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | Agent Skills | `.gemini/skills/` |
| [Google Antigravity](https://antigravity.google/docs/skills/) | Agent Skills | `.agents/skills/` |
| [Grok Build](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/08-skills.md) | Agent Skills | `.grok/skills/` |
| [GitHub Copilot](https://docs.github.com/pt/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) | Agent Skills | `.github/skills/` |
| [OpenCode](https://opencode.ai/docs/skills/) | Agent Skills | `.opencode/skills/` |
| ChatGPT, Claude, Gemini e Grok (chat) | Instruções manuais ou recurso de skills, quando disponível | Anexar ou fornecer os arquivos |
| DeepSeek, Mistral, Qwen e outros modelos | Instruções manuais ou agente compatível | Depende do ambiente utilizado |

A compatibilidade é baseada no formato aberto e na documentação dos respectivos agentes. **Ainda não foi executado um teste de ponta a ponta em cada plataforma.** Nem todos os chats oferecem instalação nativa de skills, acesso ao sistema de arquivos ou execução de Python. Os recursos disponíveis variam conforme o produto, a versão, as ferramentas e as permissões concedidas.

O arquivo `agents/openai.yaml` é uma configuração opcional específica do Codex. Os demais agentes utilizam o `SKILL.md` e os recursos compartilhados, sem depender dessa configuração.

## Instalação

Clone o repositório na pasta de skills do agente escolhido. Se o repositório estiver privado, autentique-se no GitHub antes de cloná-lo.

### Codex — instalação global

**Windows (PowerShell)**

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
git clone https://github.com/Jhontropinha/Ui-Optical-Precision.git "$HOME\.agents\skills\ui-optical-precision"
```

**macOS / Linux**

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/Jhontropinha/Ui-Optical-Precision.git ~/.agents/skills/ui-optical-precision
```

### Claude Code — instalação global

```bash
git clone https://github.com/Jhontropinha/Ui-Optical-Precision.git ~/.claude/skills/ui-optical-precision
```

### Outros agentes — instalação no projeto

Execute o comando correspondente na raiz do projeto em que deseja usar a skill. Escolha apenas o agente que utiliza.

```bash
# Codex / Google Antigravity
git clone https://github.com/Jhontropinha/Ui-Optical-Precision.git .agents/skills/ui-optical-precision

# Claude Code
git clone https://github.com/Jhontropinha/Ui-Optical-Precision.git .claude/skills/ui-optical-precision

# Gemini CLI
git clone https://github.com/Jhontropinha/Ui-Optical-Precision.git .gemini/skills/ui-optical-precision

# Grok Build
git clone https://github.com/Jhontropinha/Ui-Optical-Precision.git .grok/skills/ui-optical-precision

# GitHub Copilot
git clone https://github.com/Jhontropinha/Ui-Optical-Precision.git .github/skills/ui-optical-precision

# OpenCode
git clone https://github.com/Jhontropinha/Ui-Optical-Precision.git .opencode/skills/ui-optical-precision
```

Também é possível baixar o ZIP pelo GitHub, extrair seu conteúdo e colocar a pasta `ui-optical-precision` no diretório correspondente. Garanta que o arquivo `SKILL.md` esteja diretamente dentro dessa pasta. Reabra o agente caso a skill não apareça. Consulte os links da tabela para opções de instalação global e comandos específicos da sua versão.

### Uso em outros chats e modelos

Quando não houver suporte nativo a Agent Skills, anexe o [SKILL.md](SKILL.md) e os arquivos relevantes de [references/](references/), ou forneça seu conteúdo como instruções. Envie também o código ou as capturas de tela da interface que deseja analisar.

A execução do script e a validação no navegador são opcionais e dependem das ferramentas disponíveis. Caso não possam ser realizadas, o agente deve informar essa limitação.

## Como utilizar

No Codex, invoque explicitamente a skill com `$ui-optical-precision`. No Claude Code, utilize `/ui-optical-precision`. Em outros agentes, solicite a skill pelo nome ou utilize o mecanismo de ativação documentado pela plataforma.

Exemplo de prompt universal:

```text
Utilize a skill ui-optical-precision para auditar e aprimorar
a interface deste projeto. Corrija problemas demonstráveis de
alinhamento óptico e espaçamento, preservando a identidade visual,
a acessibilidade e as funcionalidades existentes.

Valide as alterações e informe quais verificações não puderam ser feitas.
```

A ativação implícita pode ocorrer nos agentes que oferecem esse recurso. Não é necessário utilizar um framework front-end específico ou uma API externa.

### Calculadora geométrica opcional

Execute na pasta da skill utilizando Python 3 (substitua `python` por `python3` se necessário):

```bash
python scripts/optical_geometry.py --height 40 --icon 24 --padding 16
```

A calculadora informa o raio efetivo, o espaçamento sugerido, a posição do ícone e outros valores geométricos. Ela não modifica arquivos e utiliza apenas a biblioteca padrão do Python.

## Estrutura do repositório

```text
ui-optical-precision/
├── agents/
│   └── openai.yaml
├── assets/
│   └── pill-example.html
├── references/
│   ├── geometry.md
│   ├── validation.md
│   └── video-notes.md
├── scripts/
│   └── optical_geometry.py
├── .gitignore
├── LICENSE
├── README.md
└── SKILL.md
```

- [`SKILL.md`](SKILL.md) — instruções principais e critérios de ativação compartilhados entre agentes.
- [`agents/openai.yaml`](agents/openai.yaml) — metadados opcionais da interface do Codex.
- [`references/`](references/) — geometria, validação e notas sobre o conteúdo original.
- [`scripts/optical_geometry.py`](scripts/optical_geometry.py) — calculadora opcional.
- [`assets/pill-example.html`](assets/pill-example.html) — demonstração independente de antes e depois.

## Estado da validação

O pacote inicial foi verificado quanto à integridade dos arquivos, sintaxe YAML, referências internas e comportamento da calculadora. A execução de ponta a ponta nos agentes ainda precisa ser validada. Consulte o [guia de validação](references/validation.md) para os testes de aceitação sugeridos.

## Créditos e origem da skill

A origem desta skill é um vídeo educativo criado por **José Carlos Amorim (@josecarlosamorim.ai)**, no qual ele demonstra técnicas de alinhamento óptico, geometria de botões arredondados e compensação matemática de espaçamentos em interfaces.

**Os créditos pelo conteúdo original, pela inspiração e pelos ensinamentos apresentados no vídeo pertencem a José Carlos Amorim.**

A UI Optical Precision foi desenvolvida por Jonatha Maicon (Jhontropinha) como uma adaptação independente desse vídeo para o formato aberto Agent Skills. Transformamos os ensinamentos demonstrados em instruções operacionais reutilizáveis por agentes de IA, acrescentando documentação, uma calculadora geométrica, exemplos e critérios de validação e acessibilidade.

Conheça e acompanhe o trabalho do criador do conteúdo original:

- [Instagram — @josecarlosamorim.ai](https://www.instagram.com/josecarlosamorim.ai?fqnt=MTJzbnlwOXFvOGo5bA==)
- [YouTube — José Carlos Amorim](https://youtube.com/@josecarlosamorim-ai?si=VAuOfjKC9tk-WcMP)

Consulte as [notas sobre o vídeo](references/video-notes.md) para distinguir os ensinamentos observados das extensões implementadas neste projeto.

Esta é uma adaptação independente, sem alegação de parceria, aprovação ou participação do criador original. A licença MIT aplica-se aos arquivos e à implementação deste projeto, não ao vídeo original ou a outros materiais de terceiros. O projeto também não possui vínculo oficial com OpenAI, Anthropic, Google, xAI ou outras empresas mencionadas.

## Contribuições

Issues e pull requests com exemplos reproduzíveis de interfaces, correções geométricas e melhorias de validação são bem-vindos. Sempre que possível, inclua capturas de tela de antes e depois, dimensões dos componentes e verificações relevantes de navegador ou acessibilidade.

## Licença

Distribuído sob a licença [MIT](LICENSE).
