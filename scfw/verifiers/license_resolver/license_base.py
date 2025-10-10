from dataclasses import dataclass
from enum import Enum
from typing import Optional
from typing_extensions import Self

from dataclasses import dataclass
from typing import Optional

@dataclass(eq=True, frozen=True)
class LicenseInfo:
    """
    Base class for license information for a package version.
    """
    name: str
    version: str
    license: Optional[str]

class Criticality(Enum):
    """
    Enum representing the criticality levels of a license.
    """

    WARNING = 1
    CRITICAL = 2

    def __lt__(self, other):
        """
        Compare two `Criticality` instances.

        Args:
            self: The `Criticality` to be compared on the left-hand side
            other: The `Criticality` to be compared on the right-hand side

        Returns:
            A `bool` indicating whether `<` holds between the two given `Criticality`.

        Raises:
            TypeError: The other argument given was not a `Criticality`.
        """
        if self.__class__ is not other.__class__:
            raise TypeError(
                f"'<' not supported between instances of '{self.__class__}' and '{other.__class__}'"
            )

        return self.value < other.value

    def __str__(self) -> str:
        """
        Format a `Severity` for printing.

        Returns:
            A `str` representing the given `Severity` suitable for printing.
        """
        return "None" if self.name == "Non" else self.name

    @classmethod
    def from_string(cls, s: str) -> Self:
        """
        Convert a string into a `Severity`.

        Args:
            s: The `str` to be converted.

        Returns:
            The `Severity` referred to by the given string.

        Raises:
            ValueError: The given string does not refer to a valid `Severity`.
        """
        mappings = {f"{severity}".lower(): severity for severity in cls}
        if (severity := mappings.get(s.lower())):
            return severity
        raise ValueError(f"Invalid severity '{s}'")