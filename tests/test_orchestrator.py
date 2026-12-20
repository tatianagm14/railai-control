from app.agents import orchestrator

def fake_snapshot():
    return {
        "source": "DEMO", "warning": "Datos sintéticos",
        "attribution": "DEMO", "trains": [], "incidents": [], "alerts": []
    }

def test_ollama_answer_uses_local_provider(monkeypatch):
    monkeypatch.setattr(orchestrator, "build_context",
                        lambda snapshot, question: ({"source":"DEMO"}, []))
    monkeypatch.setattr(orchestrator.settings, "llm_provider", "ollama")
    monkeypatch.setattr(orchestrator, "_ollama_generate",
                        lambda question, context: ("Respuesta de prueba", 22))
    result = orchestrator.answer_question("¿Qué ocurre?", fake_snapshot())
    assert "Respuesta de prueba" in result["answer"]
    assert "Ollama" in result["model"]
    assert result["sources"] == []

def test_guardrail_adds_no_document_warning():
    from app.agents.supervisor import apply_guardrails
    result = apply_guardrails("Respuesta.", [])
    assert "No se han recuperado documentos" in result
    assert "no es un sistema de seguridad" in result.lower()
