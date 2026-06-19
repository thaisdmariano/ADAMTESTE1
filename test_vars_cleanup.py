#!/usr/bin/env python
# -*- coding: utf-8 -*-
import json
import re as _re
from typing import List, Dict

def clean_vars_syntax(texto: str) -> str:
    """Remove a sintaxe [vars: ...] de um texto, devolvendo apenas a parte limpa."""
    cleaned = _re.sub(r'\s*\[vars:\s*.*?\]', '', texto, flags=_re.IGNORECASE)
    return cleaned.strip()

def parse_bloco_template_with_vars(texto: str) -> tuple:
    """Parseia formato: 'palavra[vars: var1, var2]' e extrai a palavra base + lista de vars."""
    match = _re.search(r'(\S+?)\s*\[vars:\s*(.*?)\]', texto, _re.IGNORECASE)
    if match:
        palavra = match.group(1)
        vars_str = match.group(2)
        vars_list = [v.strip() for v in vars_str.split(',') if v.strip()]
        return palavra, vars_list
    return texto.strip(), []

# Simulando criação de bloco com vars syntax
entrada_texto = "Olá[vars: Oi, Oie]"
entrada_reacao = ":)[vars: Sorriso]"
saidas_textos = ["Olá[vars: Saudações]"]
saida_reacao = ":D[vars: Feliz]"

# Aplicar limpeza
entrada_texto_limpa = clean_vars_syntax(entrada_texto)
entrada_reacao_limpa = clean_vars_syntax(entrada_reacao)
saidas_textos_limpos = [clean_vars_syntax(t) for t in saidas_textos]
saida_reacao_limpa = clean_vars_syntax(saida_reacao)

print("=== BEFORE CLEANUP (com syntaxe [vars: ...]) ===")
print(f"entrada_texto: {repr(entrada_texto)}")
print(f"entrada_reacao: {repr(entrada_reacao)}")
print(f"saidas_textos: {repr(saidas_textos)}")
print(f"saida_reacao: {repr(saida_reacao)}")

print("\n=== AFTER CLEANUP (limpo para memory.json) ===")
print(f"entrada_texto_limpa: {repr(entrada_texto_limpa)}")
print(f"entrada_reacao_limpa: {repr(entrada_reacao_limpa)}")
print(f"saidas_textos_limpos: {repr(saidas_textos_limpos)}")
print(f"saida_reacao_limpa: {repr(saida_reacao_limpa)}")

print("\n=== ESTRUTURA JSON SALVA NO MEMORY ===")
bloco_memory = {
    "bloco_id": 1,
    "entrada": {
        "texto": entrada_texto_limpa,
        "reacao": entrada_reacao_limpa,
        "contexto": "Saudação cotidiana e formal",
        "pensamento_interno": "Pelo que vejo o usuário está feliz..."
    },
    "saidas": [{
        "textos": saidas_textos_limpos,
        "reacao": saida_reacao_limpa,
        "contexto": "Cumprimento cotidiano"
    }]
}

print(json.dumps(bloco_memory, indent=2, ensure_ascii=False))

print("\n=== ANÁLISE ===")
print("✅ texto LIMPO no memory:", entrada_texto_limpa == "Olá")
print("✅ reacao LIMPO no memory:", entrada_reacao_limpa == ":)")
print("✅ saida texto LIMPO no memory:", saidas_textos_limpos[0] == "Olá")
print("✅ saida reacao LIMPA no memory:", saida_reacao_limpa == ":D")
