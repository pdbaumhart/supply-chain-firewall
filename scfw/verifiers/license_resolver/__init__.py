"""
Users of Supply-Chain Firewall may provide custom package verifiers representing
alternative sources of truth for the firewall to use. This module contains a template
for writing such a custom verifier.

Supply-Chain Firewall discovers verifiers at runtime via the following simple protocol.
The module implementing the custom verifier must contain a function with the following
name and signature:

```
def load_verifier() -> PackageVerifier
```

This `load_verifier` function should return an instance of the custom verifier
for Supply-Chain Firewall's use. The module may then be placed in the scfw/verifiers
directory for runtime import without further modifications. Make sure to reinstall
the `scfw` package after doing so.
"""

from scfw.ecosystem import ECOSYSTEM
from scfw.package import Package
from scfw.verifier import FindingSeverity, PackageVerifier
import logging

_log = logging.getLogger(__name__)


class LicenseVerifier(PackageVerifier):
    @classmethod
    def name(cls) -> str:
        return "LicenseVerifier"

    @classmethod
    def supported_ecosystems(cls) -> set[ECOSYSTEM]:
        return {ECOSYSTEM.Npm, ECOSYSTEM.PyPI}

    def verify(self, package: Package) -> list[tuple[FindingSeverity, str]]:

        def failure_message() -> str:
            return (
                f"Failed to identify license for package {package} via {package.ecosystem} API\n"
                f"Before proceeding, please verify the license for the package. This information\n"
                f"be found in the code repository for the package/library."
            )

        if package.ecosystem not in self.supported_ecosystems():
            return [(FindingSeverity.WARNING, f"Package ecosystem {package.ecosystem} is not supported")]
        try:
            raise ValueError("Simulated failure")
        except Exception as e:
            _log.warning(f"License resolution failed for package {package}: {e}")
            return [(FindingSeverity.WARNING, failure_message())]


def load_verifier() -> PackageVerifier:
    return LicenseVerifier()
