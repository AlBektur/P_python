from typing import Callable


def mage_counter() -> Callable:
    x = 0

    def counter() -> int:
        nonlocal x
        x += 1
        return x
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    power: int = initial_power

    def accumulator(given: int) -> int:
        nonlocal power
        power += given
        return power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:

    def enchantment(enchantment_name: str) -> str:
        return f"{enchantment_type} {enchantment_name}"
    return enchantment


def memory_vault() -> dict[str, Callable]:
    memory = {}

    def store(key, value):
        memory[key] = value

    def recall(key) -> str:
        if key in memory:
            return memory[key]
        return "Memory not found"

    return {"store": store, "recall": recall}


if __name__ == "__main__":
    print("=== Scope mysteries ===")

    counter_a = mage_counter()
    counter_b = mage_counter()

    accumulator_a = spell_accumulator(100)

    enchantment_a = enchantment_factory('Flaming')
    enchantment_b = enchantment_factory('Frozen')

    memory = memory_vault()

    print("Testing mage counter...")
    print("counter_a call 1:", counter_a())
    print("counter_a call 2:", counter_a())
    print("counter_b call 1:", counter_b())

    print("\nTesting spell accumulator...")
    print(f"Base 100, add 20: {accumulator_a(20)}")
    print(f"Base 100, add 30: {accumulator_a(30)}\n")

    print("Testing enchantment factory...")
    print(enchantment_a('Sword'))
    print(enchantment_b('Shield'))

    print("\nTesting memory vault...")
    print("Store 'secret' = 42")
    memory['store']('secret', 42)
    print("Recall 'secret':", memory['recall']('secret'))
    print("Recall 'unknown':", memory['recall']('unknown'))
