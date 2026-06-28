import sys
sys.stdout.reconfigure(encoding="utf-8")

import re
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class SectionNode:
    level: int
    title: str
    content: str
    breadcrumb: str
    parent: Optional['SectionNode'] = field(default=None, repr=False)
    children: list = field(default_factory=list)
    section_id: str = ""

    def full_text(self) -> str:
        return f"{self.title}\n{self.content}".strip()

    def full_section_with_children(self) -> str:
        parts = [self.full_text()]
        for child in self.children:
            parts.append(child.full_section_with_children())
        return "\n\n".join(p for p in parts if p)

    def to_dict(self) -> dict:
        return {
            "section_id": self.section_id,
            "level": self.level,
            "title": self.title,
            "breadcrumb": self.breadcrumb,
            "content": self.content,
            "children": [c.to_dict() for c in self.children]
        }


def build_skeleton_tree(markdown_text: str) -> SectionNode:
    root = SectionNode(level=0, title="ROOT", content="", breadcrumb="")
    lines = markdown_text.splitlines()
    heading_pattern = re.compile(r'^(#{1,3})\s+(.+)$')
    stack = [root]
    current_content_lines = []
    current_node = root
    section_counter = [0, 0, 0, 0]

    def flush_content():
        current_node.content = "\n".join(current_content_lines).strip()
        current_content_lines.clear()

    for line in lines:
        match = heading_pattern.match(line.strip())
        if match:
            flush_content()
            level = len(match.group(1))
            title = match.group(2).strip()

            while stack and stack[-1].level >= level:
                stack.pop()

            parent_node = stack[-1] if stack else root
            breadcrumb = f"{parent_node.breadcrumb} > {title}" if parent_node.breadcrumb else title

            section_counter[level] += 1
            for i in range(level + 1, 4):
                section_counter[i] = 0
            section_id = ".".join(str(section_counter[i]) for i in range(1, level + 1))

            node = SectionNode(
                level=level,
                title=title,
                content="",
                breadcrumb=breadcrumb,
                parent=parent_node,
                section_id=section_id
            )
            parent_node.children.append(node)
            stack.append(node)
            current_node = node
        else:
            stripped = line.strip()
            if stripped or current_content_lines:
                current_content_lines.append(line)

    flush_content()
    return root


def flatten_sections(root: SectionNode) -> list:
    result = []
    queue = list(root.children)
    while queue:
        node = queue.pop(0)
        result.append(node)
        queue.extend(node.children)
    return result


def print_tree(node: SectionNode, indent: int = 0):
    if node.level > 0:
        prefix = "  " * (indent - 1) + ("-- " if indent > 0 else "")
        preview = node.content[:60].replace("\n", " ") + "..." if len(node.content) > 60 else node.content.replace("\n", " ")
        print(f"{prefix}[H{node.level}] {node.title}")
        if preview:
            print(f"{'  ' * indent}    >> {preview}")
    for child in node.children:
        print_tree(child, indent + 1)


if __name__ == "__main__":
    import sys, os
    sys.path.insert(0, os.path.dirname(__file__))
    from config import SAMPLES_DIR

    sample_path = os.path.join(SAMPLES_DIR, "sample_policy.md")
    with open(sample_path, "r", encoding="utf-8") as f:
        markdown = f.read()

    root = build_skeleton_tree(markdown)
    print("=== SKELETON TREE ===\n")
    print_tree(root)
    print("\n=== FLAT SECTIONS ===\n")
    for s in flatten_sections(root):
        print(f"[{s.section_id}] {s.breadcrumb}")
