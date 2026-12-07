from typing import List


artifacts: List[dict] = [
    {
        'name': 'Wind Cloak',
        'power': 65,
        'type': 'armor'
    },
    {
        'name': 'Lightning Rod',
        'power': 120,
        'type': 'accessory'
    },
    {
        'name': 'Storm Crown',
        'power': 108,
        'type': 'relic'
    },
    {
        'name': 'Shadow Blade',
        'power': 78,
        'type': 'relic'
    }]

mages: List[dict] = [
    {
        'name': 'Casey',
        'power': 53,
        'element': 'lightning'
    },
    {
        'name': 'Morgan',
        'power': 99,
        'element': 'water'
    },
    {
        'name': 'Phoenix',
        'power': 78,
        'element': 'water'
    },
    {
        'name': 'Jordan',
        'power': 68,
        'element': 'fire'
    },
    {
        'name': 'Morgan',
        'power': 88,
        'element': 'fire'
    }]

spells: list[str] = ['flash', 'darkness', 'heal', 'shield']


def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    artifact_sorted = list(
        sorted(artifacts, reverse=True, key=lambda k: k["power"])
    )
    return artifact_sorted


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(
        filter(lambda x: x['power'] >= min_power, mages)
    )


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: "* " + spell + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    min_power = min(mages, key=lambda x: x['power'])['power']
    max_power = max(mages, key=lambda x: x['power'])['power']
    avg_power = round(sum(map(lambda x: x['power'], mages)) / len(mages), 2)

    return {
        'max_power': max_power,
        'min_power': min_power,
        'avg_power': avg_power
    }


if __name__ == '__main__':
    print('Testing artifact sorter...')
    res_1: list[dict] = artifact_sorter(artifacts)
    print(
        f"{res_1[0]['name']} ({res_1[0]['power']} power) comes "
        f"before {res_1[1]['name']} ({res_1[1]['power']} power)"
    )

    print("\nTesting spell transformer...")
    sp = spell_transformer(spells)
    print(f"{sp[0]} {sp[1]} {sp[2]}")
