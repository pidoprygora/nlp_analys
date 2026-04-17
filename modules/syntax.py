"""Syntactic dependency parsing utilities based on Stanza."""

from __future__ import annotations

from collections import defaultdict

from modules.morphology import get_stanza_pipeline, localize_pos

DEP_LABELS_UK = {
    "ROOT": "головний член",
    "nsubj": "підмет",
    "csubj": "підмет (підрядне)",
    "obj": "додаток",
    "iobj": "непрямий додаток",
    "obl": "обставина",
    "advmod": "обставина",
    "amod": "означення",
    "nmod": "означення",
    "acl": "означення (дієприкм.)",
    "xcomp": "складений присудок",
    "ccomp": "підрядна частина",
    "aux": "допоміжне дієслово",
    "cop": "зв'язка",
    "case": "прийменник",
    "cc": "сурядний сполучник",
    "conj": "однорідний член",
    "compound": "складова назви",
    "mark": "підрядний сполучник",
    "det": "означальне слово",
    "punct": "пунктуація",
}


def analyze_dependencies(text: str) -> list[dict[str, str]]:
    """
    Build a structured dependency representation for each token.

    Returns:
        A list with token-level dependency information.
    """
    nlp = get_stanza_pipeline()
    doc = nlp(text)
    dependencies: list[dict[str, str]] = []

    for sentence in doc.sentences:
        words = sentence.words
        for word in words:
            head_word = words[word.head - 1] if word.head and word.head > 0 else word
            children = ", ".join(w.text for w in words if w.head == word.id) or "_"
            dependencies.append(
                {
                    "token": word.text,
                    "dep": word.deprel or "_",
                    "dep_uk": localize_dep(word.deprel or ""),
                    "head": head_word.text,
                    "head_pos": head_word.upos or "_",
                    "head_pos_uk": localize_pos(head_word.upos or ""),
                    "children": children,
                }
            )
    return dependencies


def dependency_tree_lines(text: str) -> list[str]:
    """
    Return a readable dependency tree as formatted lines.

    The tree is represented per sentence with parent -> child relations.
    """
    nlp = get_stanza_pipeline()
    doc = nlp(text)
    lines: list[str] = []

    for sent_idx, sentence in enumerate(doc.sentences, start=1):
        lines.append(f"Речення {sent_idx}: {sentence.text}")
        words = sentence.words

        child_map: dict[int, list[int]] = defaultdict(list)
        roots: list[int] = []

        for word in words:
            if word.head == 0 or word.head == word.id:
                roots.append(word.id)
            else:
                child_map[word.head].append(word.id)

        word_by_id = {w.id: w for w in words}

        def walk(node_id: int, depth: int) -> None:
            w = word_by_id.get(node_id)
            if w is None:
                return
            indent = "  " * depth
            dep_uk = localize_dep(w.deprel or "")
            lines.append(f"{indent}- {w.text} ({dep_uk})")
            for child_id in sorted(child_map.get(node_id, [])):
                walk(child_id, depth + 1)

        for root_id in roots:
            walk(root_id, 0)

        lines.append("")

    if lines and not lines[-1]:
        lines.pop()
    return lines


def localize_dep(dep_label: str) -> str:
    """Translate dependency label to a Ukrainian sentence role."""
    return DEP_LABELS_UK.get(dep_label, "інша синтаксична роль")
