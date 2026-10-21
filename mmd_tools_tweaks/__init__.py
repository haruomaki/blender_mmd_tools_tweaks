"""
mmd_tools_tweaks/__init__.py
"""

import builtins
from . import tw


def register():
    # Add to interactive console namespace
    builtins.tw = tw  # pyright: ignore[reportAttributeAccessIssue]
    print("[MMD Tools Tweaks] 'tw' added to global namespace.")


def unregister():
    if hasattr(builtins, "homology"):
        del builtins.tw  # pyright: ignore[reportAttributeAccessIssue]
        print("[MMD Tools Tweaks] 'tw' deleted from global namespace.")
