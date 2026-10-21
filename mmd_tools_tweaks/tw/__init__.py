"""
mmd_tools_tweaks/tw/__init__.py
"""


def reload():
    # Import here to avoid appearing directly under tw
    import importlib
    import pkgutil
    import sys

    # This package's own information (tw)
    package = sys.modules[__name__]

    # Enumerate modules directly under tw
    for _, name, _ in pkgutil.iter_modules(package.__path__):
        full_name = f"{__name__}.{name}"

        if full_name in sys.modules:
            # If already loaded, reload explicitly. Otherwise, it won't be refreshed.
            importlib.reload(sys.modules[full_name])
        else:
            importlib.import_module(full_name)

        print("[MMD Tools Tweaks] module added:", full_name)

    print("[MMD Tools Tweaks] modules reload completed.")


reload()
