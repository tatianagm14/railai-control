DISCLAIMER = ("Información orientativa basada en datos públicos. No es un sistema de seguridad "
              "ni sustituye a los procedimientos oficiales o al personal ferroviario autorizado.")

def apply_guardrails(answer: str, sources: list[dict]) -> str:
    if not sources:
        answer += "\n\nNo se han recuperado documentos de procedimiento; no puedo fundamentar una instrucción operativa."
    return answer + "\n\n" + DISCLAIMER
