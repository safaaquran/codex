def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients

    valid_ingredients: list[str] = light_spell_allowed_ingredients()
    lowered_ingredients: str = ingredients.lower()

    for item in valid_ingredients:
        if item in lowered_ingredients:
            return f"{ingredients} - VALID"

    return f"{ingredients} - INVALID"
