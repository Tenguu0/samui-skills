<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/marca/lockup-escuro.svg">
    <img src="docs/marca/lockup-claro.svg" alt="Nivela" width="420">
  </picture>
</p>

<p align="center">
  <b>O áudio do seu vídeo no volume certo.</b><br>
  Mede, corrige e confere o som antes de publicar: loudness, true peak, ruído, voz baixa e música por cima da fala.<br>
  Skill para agentes, com scripts que rodam em qualquer terminal.
</p>

<p align="center">
  <img alt="Skill para agentes" src="https://img.shields.io/badge/skill-Claude%20Code%20%C2%B7%20claude.ai-FFC93C">
  <img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white">
  <img alt="FFmpeg" src="https://img.shields.io/badge/FFmpeg-obrigat%C3%B3rio-007808?logo=ffmpeg&logoColor=white">
  <a href="LICENSE"><img alt="Licença MIT" src="https://img.shields.io/badge/licen%C3%A7a-MIT-A36F00"></a>
</p>

<p align="center">
  <img src="docs/capa.jpg" alt="Nivela: medição de loudness e true peak no terminal" width="100%">
</p>

O **Nivela** é uma skill de pós-produção de áudio para vídeo. Você entrega o arquivo para o agente e ele mede o loudness e o true peak, procura clipping, silêncio, ruído, voz baixa e música brigando com a narração, corrige o que dá para corrigir com segurança e mede de novo depois do render.

Tudo roda local, em Linux, macOS ou servidor sem tela, com Python e FFmpeg. O original nunca é tocado: os scripts gravam o resultado em outro arquivo e devolvem um relatório em JSON que dá para guardar junto do vídeo.

*English summary at the end.*

## O que ela faz

| Etapa | O que acontece |
|---|---|
| Diagnóstico | Loudness integrado, true peak, indicadores de clipping, silêncio, ruído, voz baixa e competição de música, com estado explícito quando a medida é incerta |
| Correção | Normalização em duas passagens, redução de ruído conservadora, ducking da trilha em stems e ganho de voz com teto |
| Conferência | Verificação depois do render e gate numérico de loudness e true peak (`--strict`) |
| Lote | QC de uma pasta inteira com relatório JSON, log JSONL, cache por conteúdo, timeout e nova tentativa limitada |
| Regras | Alvos de broadcast e streaming, uso de ferramentas de IA, segurança, escala e passagem de bastão entre agentes especializados |

## Antes de confiar

- As heurísticas não garantem inteligibilidade nem qualidade auditiva. Elas apontam onde ouvir.
- O gate objetivo embutido cobre apenas loudness e true peak. Outros requisitos de entrega precisam de verificações próprias.
- A arquitetura de fila distribuída e multiagentes é um contrato de integração, não um serviço já implantado.

Teste com mídia real e com o perfil de entrega do seu contrato antes de usar em produção.

## Instalação

**Claude Code, para todos os projetos:**

```bash
git clone https://github.com/bnthrxrp/nivela.git ~/.claude/skills/audio-mixing-mastering-video
```

**Claude Code, só em um projeto:** clone na pasta `.claude/skills/audio-mixing-mastering-video` na raiz do projeto.

A skill aparece na sessão seguinte. O diretório completo é necessário: [SKILL.md](SKILL.md) encaminha para `references/`, `scripts/` e os contratos em `assets/`.

**claude.ai:** compacte a pasta em .zip (com o `SKILL.md` na raiz do zip) e envie na área de Skills das configurações da conta. Os scripts só rodam se o ambiente tiver execução de código e FFmpeg.

## Uso rápido

Requisitos: Python 3.10+, FFmpeg e FFprobe com os filtros necessários. O núcleo usa só a biblioteca padrão do Python. WebRTC VAD e ferramentas ou modelos de IA são opcionais. Os alvos abaixo são exemplos, não requisitos universais.

```bash
python3 scripts/audio_qc.py entrada.wav --target-i -16 --target-tp -2 --strict --report qc.json
python3 scripts/normalize_loudness.py entrada.wav master.wav --target-i -16 --target-tp -2 --target-lra 11
python3 scripts/batch_qc.py input/ reports/ --jobs 2 --target-i -16 --target-tp -2 --strict
python3 -m unittest discover -s tests -v
```

`audio_qc.py --strict` retorna 0 apenas se os dois gates numéricos tiverem alvos e passarem; 2 indica gate falho ou indeterminado e 1, erro. Sem `--strict`, código 0 indica execução concluída, não aprovação. A normalização produz WAV float e rejeita fallback dinâmico por padrão; `--allow-dynamic` só é apropriado se a política permitir. Os scripts não sobrescrevem saídas e nunca modificam o original.

## Referências

| Arquivo | Conteúdo |
|---|---|
| [fundamentos-diagnostico.md](references/fundamentos-diagnostico.md) | Fundamentos e matriz de diagnóstico |
| [deteccao-correcao.md](references/deteccao-correcao.md) | Contrato de detecção, medidas, limitações e política de decisão |
| [mixagem-masterizacao.md](references/mixagem-masterizacao.md) | Diálogo, música, efeitos, ambientes e conformação final |
| [loudness-entrega.md](references/loudness-entrega.md) | Alvos de loudness e true peak por destino, normas e medição |
| [workflows-qc.md](references/workflows-qc.md) | Fluxos por tipo de projeto e checklists de cada fase |
| [automacao-headless.md](references/automacao-headless.md) | Execução em servidor, stems, fala e WER, lote, Docker e sincronismo |
| [ferramentas-ai.md](references/ferramentas-ai.md) | Quando usar cada ferramenta de DSP e de IA, e os limites de cada uma |
| [arquitetura-enterprise.md](references/arquitetura-enterprise.md) | Estados, papéis de agentes, gates, retry e escala |

## Marca

<img src="docs/marca/icone.svg" alt="Ícone do Nivela" width="72" align="left">

Nivelar é o que se faz com o áudio de um vídeo: deixar voz, trilha e efeitos no mesmo patamar e dentro do limite da plataforma. O símbolo é uma forma de onda presa entre duas linhas, o piso e o teto. Os arquivos estão em [`docs/marca`](docs/marca): símbolo em uma cor, para fundo escuro e claro, ícone e as versões com o nome. O nome foi desenhado a partir da [Schibsted Grotesk](https://github.com/schibsted/schibsted-grotesk) (SIL Open Font License), convertida em contornos.

<br clear="left">

## Licença

[MIT](LICENSE). Ferramentas, modelos e normas de terceiros têm licenças e condições próprias.

---

## English summary

**Nivela** (Portuguese for "it levels"). **Your video's audio at the right volume.** An agent skill for audio post-production on video. It measures integrated loudness and true peak, flags clipping, silence, noise, quiet dialogue and music competing with speech, applies safe fixes (two-pass loudness normalization, conservative denoise, ducking on stems, capped dialogue gain) and re-measures after render. Batch QC writes JSON reports and JSONL logs with a content cache, timeout and bounded retry. Everything runs locally and headless with Python 3.10+ and FFmpeg; originals are never modified.

Install for Claude Code with `git clone https://github.com/bnthrxrp/nivela.git ~/.claude/skills/audio-mixing-mastering-video`, or zip the folder and upload it under Skills on claude.ai. The skill text is in Brazilian Portuguese. The built-in objective gate covers loudness and true peak only; the heuristics point to where to listen and do not guarantee intelligibility. MIT licensed.
