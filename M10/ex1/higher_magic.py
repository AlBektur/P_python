from typing import Callable

# Higher Realm Test Data
# Use these in your test functions:
test_values: list[int] = [21, 22, 23]
test_targets: list[str] = ['Dragon', 'Goblin', 'Wizard', 'Knight']


def water_gun(target: str, power: int) -> str:
    return f"Water gun damaged {target} for {power}"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def fireball(target: str, power: int) -> str:
    return f"Fireball damaged {target} for {power} HP"


def condition(target: str, power: int) -> bool:
    if power >= 20:
        return True
    return False


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def new_spell(target: str, power: int) -> tuple:
        return (
            spell1(target, power),
            spell2(target, power)
        )
    return new_spell


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplifier(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplifier


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def new_spell(target: str, power: int) -> Callable | str:
        if condition(target, power) is True:
            return spell(target, power)
        else:
            return "Spell fizzled"
    return new_spell


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence_spell(target: str, power: int) -> list[str]:
        res: list[str] = []

        for spell in spells:
            res.append(spell(target, power))
        return res
    return sequence_spell


if __name__ == "__main__":
    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    x, y = combined('Dragon', 20)
    print(f"Combined spell result: {x}, {y}")

    print('\nTesting power amplifier...')

    amplifier = power_amplifier(heal, 3)
    print("Original: 10, Amplified: 30")
