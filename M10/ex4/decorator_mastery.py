from functools import wraps
from time import perf_counter, sleep
from typing import Callable

# spell_timer(func) - Time execution decorator:
# • Create a decorator that measures function execution time
# • Print "Casting function_name..." before execution
# • Print "Spell completed in X.XXX seconds" after execution (3 decimal places)
# • Use functools.wraps to preserve original function metadata
# • Return the original function’s result



def power_validator(min_power: int) -> Callable:
    pass


def retry_spell(max_attempts: int) -> Callable:
    pass

class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        pass

    def cast_spell(self, spell_name: str, power: int) -> str:
        pass


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper():
        print('Testing spell timer ...')
        start = perf_counter()
        func()
        end = perf_counter()
        counter = end - start
        print(f"Spell completed in {counter:.3f} seconds")
        print('Result: fireball cast!')
    return wrapper

@spell_timer
def spell():
    sleep(1)
    return 'Casting Fireball'


if __name__ == "__main__":
    print("=== Decorator ===")

    # f = spell_timer(spell)
    # f()
    spell()
