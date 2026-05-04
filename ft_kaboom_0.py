from alchemy.grimoire.light_spellbook import light_spell_record

print("=== Kaboom 0 ===")
print("Using grimoire module directly")
result: str = light_spell_record(
        "Fantasy", "Earth, wind and fire"
        )
print(f"Testing record light spell: Spell record: {result}")
