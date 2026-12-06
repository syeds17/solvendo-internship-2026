
import re
import unicodedata


WORD_ALIASES = {
    "intl": "international",
    "int'l": "international",
    "bros": "brothers",
    "corp": "corporation",
    "co": "company",
    "ltd": "limited",
    "pvt": "private",
    "incorporated": "inc",
    "o/s": "overseas",
}

SUFFIX_ALIASES = {
    "p l c": "plc",
    "public limited company": "plc",
    "co ltd": "company limited",
    "pte ltd": "pte limited",
    "pvt ltd": "private limited",
    "b v": "bv",
    "s a": "sa",
    "s a r l": "sarl",
    "g m b h": "gmbh",
}


def normalize_company_name(name: str) -> str:
    """
    Normalize company names.

    Standardizes common abbreviations, punctuation,
    spelling conventions and legal suffix variations.
    """

    if not name:
        return ""

    name = unicodedata.normalize("NFKC", str(name))
    name = name.casefold().strip()

    # Standardize ampersands.
    name = re.sub(r"\s*&\s*", " and ", name)

    # Standardize apostrophes and punctuation.
    name = name.replace("’", "'")
    name = re.sub(r"[^\w\s]", " ", name)
    name = re.sub(r"\s+", " ", name).strip()

    tokens = name.split()

    # Expand common abbreviations.
    tokens = [
        WORD_ALIASES.get(token, token)
        for token in tokens
    ]

    # Canonicalize multi-word legal suffixes.
    normalized = []
    i = 0

    suffixes = sorted(
        SUFFIX_ALIASES.items(),
        key=lambda item: len(item[0].split()),
        reverse=True,
    )

    while i < len(tokens):
        matched = False

        for source, replacement in suffixes:
            source_tokens = source.split()
            length = len(source_tokens)

            if tokens[i:i + length] == source_tokens:
                normalized.extend(replacement.split())
                i += length
                matched = True
                break

        if not matched:
            normalized.append(tokens[i])
            i += 1

    return " ".join(normalized)


if __name__ == "__main__":
    examples = [
        "Narayan and Sons Electronics P.L.C.",
        "Narayan & Sons Electronics PLC",
        "Erian Engineering Pte Ltd",
        "Erian National Engineering PTE LTD",
        "Narayan Intl Chemicals Private Ltd",
        "Narayan International Chemicals Pvt Ltd",
        "Nimbus Brothers Resins Private Limited",
        "Nimbus Bros. Resins Pvt Limited",
        "Hirawan Group Chemicals Corporation",
        "HIRAWAN GROUP CHEMICALS CORP",
    ]

    for name in examples:
        print(f"{name}")
        print(f"  -> {normalize_company_name(name)}\n")
