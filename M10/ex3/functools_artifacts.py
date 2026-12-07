from functools import reduce, partial, lru_cache, singledispatch
from typing import Callable, Any
from operator import add, mul

spell_powers = [14, 50, 31, 43, 24, 47]
operations = ['add', 'multiply', 'max', 'min']
fibonacci_tests = [15, 17, 9]


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    if operation == 'add':
        return reduce(add, spells)
    elif operation == 'multiply':
        return reduce(mul, spells)
    elif operation == 'max':
        return reduce(max, spells)
    elif operation == 'min':
        return reduce(min, spells)
    else:
        raise ValueError(f"Invalid operation {operation}")


def attack(power: int, element: str, target: str) -> str:
    return f"Attacked {target} with {element} element, power: {power}"


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    enchanter_1 = partial(base_enchantment, power=50, element='fire')
    enchanter_2 = partial(base_enchantment, power=50, element='ice')
    enchanter_3 = partial(base_enchantment, power=50, element='earth')

    return {
        'fire': enchanter_1,
        'ice': enchanter_2,
        'earth': enchanter_3
    }


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n must be >= 0")
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def base(value: Any) -> str:
        return "Unknown spell type"

    @base.register
    def _(value: int) -> str:
        return f"Damage spell: {value} damage"

    @base.register
    def base_str(value: str) -> str:
        return f"Enchantment: {value}"

    @base.register
    def base_list(value: list) -> str:
        return f"Multi-cast: {len(value)} spells"

    return base


if __name__ == "__main__":
    print("Testing spell reducer...")
    print(
        f"Sum: {spell_reducer(spell_powers, 'add')}\n"
        f"Product: {spell_reducer(spell_powers, 'multiply')}\n"
        f"Max: {spell_reducer(spell_powers, 'max')}\n"
    )

    print("Testing memoized fibonacci...")
    print(
        f"Fib(0): {memoized_fibonacci(0)}\n"
        f"Fib(1): {memoized_fibonacci(1)}\n"
        f"Fib(10): {memoized_fibonacci(10)}\n"
        f"Fib(55): {memoized_fibonacci(15)}\n"
    )

    print('Testing spell dispatcher...')
    dispatch = spell_dispatcher()

    print(dispatch(123))
    print(dispatch('fireball'))
    print(dispatch(['fire', 'ice', 'wind']))
