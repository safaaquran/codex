from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    valid_ingredients: list[str] = dark_spell_allowed_ingredients()
    lowered_ingredients: str = ingredients.lower()

    for item in valid_ingredients:
        if item in lowered_ingredients:
            return f"{ingredients} - VALID"

    return f"{ingredients} - INVALID"
