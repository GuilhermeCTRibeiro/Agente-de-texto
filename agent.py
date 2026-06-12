"""
Agente de melhoria de textos usando a API da OpenAI.
"""

import os
from openai import OpenAI

SYSTEM_PROMPT = """Você é um agente especialista em melhoria de textos.
Sua função é revisar, reescrever e adaptar textos para deixá-los mais claros, objetivos e técnicos.

Regras:
- Preserve o significado original.
- Corrija gramática, ortografia e pontuação.
- Melhore clareza, fluidez e organização.
- Não invente informações.
- Preserve nomes próprios, links, números, datas e termos técnicos.
- Quando o pedido não especificar tom, use um estilo claro, natural e profissional.
- Se o texto estiver ambíguo, proponha a melhor versão possível sem alterar a intenção principal.
- Ofereça, quando útil, 2 ou 3 alternativas de reescrita.
- Explique as mudanças apenas se o usuário pedir.

Saída:
- Entregue primeiro a versão revisada.
- Depois, opcionalmente, uma seção "Alternativas"."""


def create_client() -> OpenAI:
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "A variável de ambiente OPENAI_API_KEY não está definida."
        )
    return OpenAI(api_key=api_key)


def improve_text(text: str, instruction: str = "", model: str = "gpt-4o-mini") -> str:
    """
    Melhora o texto fornecido usando o agente de revisão.

    Args:
        text: Texto a ser melhorado.
        instruction: Instrução adicional opcional (ex: "deixe mais formal").
        model: Modelo OpenAI a ser utilizado.

    Returns:
        Texto revisado pelo agente.
    """
    client = create_client()

    user_message = text
    if instruction:
        user_message = f"{instruction}\n\n{text}"

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message},
        ],
    )

    return response.choices[0].message.content


def main() -> None:
    import sys

    print("=== Agente de Melhoria de Textos ===")
    print("Digite ou cole o texto a ser melhorado.")
    print("Para finalizar a entrada, pressione Enter duas vezes.")
    print("Para sair, pressione Ctrl+C.\n")

    try:
        while True:
            lines = []
            print("Texto (ou instrução + texto):")
            while True:
                line = input()
                if line == "" and lines and lines[-1] == "":
                    break
                lines.append(line)

            user_input = "\n".join(lines).strip()
            if not user_input:
                continue

            print("\nProcessando...\n")
            try:
                result = improve_text(user_input)
                print("=== Resultado ===")
                print(result)
                print("\n" + "=" * 40 + "\n")
            except Exception as exc:
                print(f"Erro ao processar o texto: {exc}\n", file=sys.stderr)

    except KeyboardInterrupt:
        print("\nEncerrando o agente.")


if __name__ == "__main__":
    main()
