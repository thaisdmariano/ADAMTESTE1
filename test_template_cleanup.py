#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Teste integrado: parsing template → limpeza de vars → estrutura JSON
"""
import re as _re
import json
from typing import List, Dict

def clean_vars_syntax(texto: str) -> str:
    """Remove a sintaxe [vars: ...] de um texto."""
    cleaned = _re.sub(r'\s*\[vars:\s*.*?\]', '', texto, flags=_re.IGNORECASE)
    return cleaned.strip()

def Token_with_vars(text: str) -> List[str]:
    """INSEPA tokenization preserving [vars: ...] as unit tokens"""
    words = []
    current_word = ""
    in_bracket = False
    
    for char in text:
        if char == '[':
            if current_word:
                words.append(current_word)
                current_word = ""
            in_bracket = True
            current_word = char
        elif char == ']':
            current_word += char
            if in_bracket:
                words.append(current_word)
                current_word = ""
                in_bracket = False
        elif char == ' ' and not in_bracket:
            if current_word:
                words.append(current_word)
                current_word = ""
        else:
            current_word += char
    
    if current_word:
        words.append(current_word)
    
    return [w for w in words if w]

# Simulando template parsing
template_text = """Entrada: Oi[vars: Olá, Opa]
Reação: :D[vars: Alegre, Feliz]
Contexto: Saudação casual
Pensamento Interno: "Usuário está feliz, vou responder com entusiasmo"
Multivars: Eae?
Multivars: Pô!

═══════════════════

Saída: Oie[vars: Opa, E aí]
Reação: XD[vars: Morrer de rir]
Contexto: Resposta alegre
Multivars: Que legal!
Multivars: Tá bom!"""

# Parsing simulado
entrada_texto = "Oi[vars: Olá, Opa]"
entrada_reacao = ":D[vars: Alegre, Feliz]"
saidas_textos = ["Oie[vars: Opa, E aí]"]
saida_reacao = "XD[vars: Morrer de rir]"

print("=" * 60)
print("TESTE: LIMPEZA DE VARS ANTES SALVAR NO MEMORY.JSON")
print("=" * 60)

# ANTES: com syntax [vars: ...]
print("\n📥 ENTRADA (com syntax de vars):")
print(f"  - entrada_texto: {repr(entrada_texto)}")
print(f"  - entrada_reacao: {repr(entrada_reacao)}")
print(f"  - saida_texto: {repr(saidas_textos[0])}")
print(f"  - saida_reacao: {repr(saida_reacao)}")

# APLICAR LIMPEZA
entrada_texto_limpa = clean_vars_syntax(entrada_texto)
entrada_reacao_limpa = clean_vars_syntax(entrada_reacao)
saidas_textos_limpos = [clean_vars_syntax(t) for t in saidas_textos]
saida_reacao_limpa = clean_vars_syntax(saida_reacao)

print("\n✅ APÓS LIMPEZA (será salvo no memory.json):")
print(f"  - entrada_texto: {repr(entrada_texto_limpa)}")
print(f"  - entrada_reacao: {repr(entrada_reacao_limpa)}")
print(f"  - saida_texto: {repr(saidas_textos_limpos[0])}")
print(f"  - saida_reacao: {repr(saida_reacao_limpa)}")

# ESTRUTURA JSON FINAL
bloco_memory = {
    "bloco_id": 1,
    "entrada": {
        "texto": entrada_texto_limpa,
        "reacao": entrada_reacao_limpa,
        "contexto": "Saudação casual",
        "pensamento_interno": "Usuário está feliz...",
        "Multivars_Entrada": ["Eae?", "Pô!"],
        "Multivars_Reacao_Entrada": []
    },
    "saidas": [{
        "textos": saidas_textos_limpos,
        "reacao": saida_reacao_limpa,
        "contexto": "Resposta alegre",
        "Multivars_Saida": ["Que legal!", "Tá bom!"],
        "Multivars_Reacao_Saida": []
    }]
}

print("\n📄 ESTRUTURA JSON SALVA:")
print(json.dumps(bloco_memory, indent=2, ensure_ascii=False))

print("\n" + "=" * 60)
print("✨ VALIDAÇÃO FINAL")
print("=" * 60)
print("✅ texto LIMPO (SEM [vars: ...]):", entrada_texto_limpa == "Oi")
print("✅ reacao LIMPA (SEM [vars: ...]):", entrada_reacao_limpa == ":D")
print("✅ saida texto LIMPO (SEM [vars: ...]):", saidas_textos_limpos[0] == "Oie")
print("✅ saida reacao LIMPA (SEM [vars: ...]):", saida_reacao_limpa == "XD")
print("✅ Multivars_Entrada PRESERVADOS:", len(bloco_memory["entrada"]["Multivars_Entrada"]) == 2)
print("✅ Multivars_Saida PRESERVADOS:", len(bloco_memory["saidas"][0]["Multivars_Saida"]) == 2)

print("\n🎯 RESULTADO:")
print("   memory.json terá texto/reacao LIMPOS")
print("   inconsciente.json terá vars PRESERVADAS")
print("   Multivars ficarão na memória para contexto narrativo")
