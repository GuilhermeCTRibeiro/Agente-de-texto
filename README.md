# Agente de Texto

Agente especialista em melhoria de textos. Revisa, reescreve e adapta textos para deixá-los mais claros, objetivos e técnicos.

## Funcionalidades

- Corrige gramática, ortografia e pontuação.
- Melhora clareza, fluidez e organização.
- Preserva o significado original, nomes próprios, links, números, datas e termos técnicos.
- Oferece alternativas de reescrita quando útil.
- Aceita instruções de tom (ex: "deixe mais formal", "simplifique").

## Pré-requisitos

- Python 3.9+
- Chave de API da OpenAI

## Instalação

```bash
pip install -r requirements.txt
```

## Configuração

Exporte sua chave de API da OpenAI:

```bash
export OPENAI_API_KEY="sua-chave-aqui"
```

## Uso

### Modo interativo (CLI)

```bash
python agent.py
```

Digite ou cole o texto e pressione Enter duas vezes para processar.

### Uso como módulo

```python
from agent import improve_text

# Melhoria simples
resultado = improve_text("Eu fui na reunião e falei as coisas que precisava falar.")
print(resultado)

# Com instrução de tom
resultado = improve_text(
    "Eu fui na reunião e falei as coisas que precisava falar.",
    instruction="Deixe mais formal e objetivo."
)
print(resultado)
```

## Exemplo de saída

**Entrada:**
> Eu fui na reunião e falei as coisas que precisava falar.

**Saída:**
> Participei da reunião e apresentei os pontos necessários.
>
> **Alternativas:**
> 1. Estive presente na reunião e comuniquei os itens relevantes.
> 2. Compareci à reunião e expus os tópicos pertinentes.
