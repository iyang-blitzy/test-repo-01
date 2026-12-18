"""Catalogue of the UI components the ``/hi`` page can render at random."""

import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Component:
    """One renderable component: its selection key, family, label and template."""

    name: str  # catalogue key, used by ?pick= and by data-component in the HTML
    family: str  # one of "control", "display", "layout"
    label: str  # human label shown on the page
    fragment: str  # template path relative to the templates root

    def __post_init__(self) -> None:
        """Reject a family that has no ``FAMILY_LABELS`` entry to caption it with."""
        if self.family not in FAMILY_LABELS:
            raise ValueError(
                f"Family {self.family!r} has no FAMILY_LABELS entry; add one in app/components.py"
            )


FAMILY_LABELS = {"control": "Control", "display": "Display", "layout": "Layout"}

FAMILY_CHOICES = {"control", "display", "layout", "any"}

CATALOGUE = (
    Component(name="button", family="control", label="Button", fragment="components/button.html"),
    Component(name="toggle", family="control", label="Toggle", fragment="components/toggle.html"),
    Component(name="field", family="control", label="Text field", fragment="components/field.html"),
    Component(name="card", family="display", label="Stat card", fragment="components/card.html"),
    Component(name="alert", family="display", label="Alert", fragment="components/alert.html"),
    Component(name="progress", family="display", label="Progress meter", fragment="components/progress.html"),
    Component(name="grid", family="layout", label="Card grid", fragment="components/grid.html"),
    Component(name="split", family="layout", label="Split panel", fragment="components/split.html"),
    Component(name="stack", family="layout", label="Stack", fragment="components/stack.html"),
)

BY_NAME = {c.name: c for c in CATALOGUE}


def choose(family: str) -> Component:
    """Draw one catalogue entry from ``family``, or from all entries when it is ``"any"``.

    The caller validates ``family`` against ``FAMILY_CHOICES`` first. Draws are with
    replacement and nothing is remembered, so consecutive requests may repeat.
    """
    if family == "any":
        return random.choice(CATALOGUE)
    return random.choice([c for c in CATALOGUE if c.family == family])
