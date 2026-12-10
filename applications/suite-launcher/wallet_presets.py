"""
SeedTools Wallet Presets

Standard deterministic wallet derivation presets.
"""

PRESETS = {
    "BIP44": {
        "purpose": "44'",
        "path": "m/44'/0'/0'/0/0",
        "address_type": "P2PKH",
        "description": "Legacy",
    },
    "BIP49": {
        "purpose": "49'",
        "path": "m/49'/0'/0'/0/0",
        "address_type": "P2SH-P2WPKH",
        "description": "Nested SegWit",
    },
    "BIP84": {
        "purpose": "84'",
        "path": "m/84'/0'/0'/0/0",
        "address_type": "P2WPKH",
        "description": "Native SegWit P2WPKH",
    },
    "BIP86": {
        "purpose": "86'",
        "path": "m/86'/0'/0'/0/0",
        "address_type": "P2TR",
        "description": "Taproot",
    },
}


def get_preset(name):
    """
    Return preset by name.
    """

    return PRESETS.get(name)


def list_presets():
    """
    Return available preset names.
    """

    return list(PRESETS.keys())


def get_default_preset():
    return PRESETS["BIP84"]
