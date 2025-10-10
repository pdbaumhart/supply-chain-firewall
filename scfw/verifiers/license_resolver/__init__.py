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
from scfw.verifiers.license_resolver.npm_license_resolver import NpmLicenseResolver

_log = logging.getLogger(__name__)


class LicenseVerifier(PackageVerifier):
    @classmethod
    def name(cls) -> str:
        return "LicenseVerifier"

    @classmethod
    def supported_ecosystems(cls) -> set[ECOSYSTEM]:
        return {ECOSYSTEM.Npm, ECOSYSTEM.PyPI}


    def verify(self, package: Package) -> list[tuple[FindingSeverity, str]]:
        from scfw.verifiers.license_resolver.npm_license_resolver import NpmLicenseResolver
        from scfw.verifiers.license_resolver.pypi_license_resolver import PyPiLicenseResolver

        def failure_message() -> str:
            return (
                f"Failed to identify license for package {package} via {package.ecosystem} API\n"
                f"Before proceeding, please verify the license for the package. This information\n"
                f"be found in the code repository for the package/library."
            )

        if package.ecosystem not in self.supported_ecosystems():
            return [(FindingSeverity.WARNING, f"Package ecosystem {package.ecosystem} is not supported")]

        resolver_map = {
            ECOSYSTEM.Npm: NpmLicenseResolver,
            ECOSYSTEM.PyPI: PyPiLicenseResolver,
        }

        try:
            resolver = resolver_map.get(package.ecosystem)
            if resolver:
                license_info = resolver.fetch_license(package.name, package.version)
                if not license_info.license:
                    return [(FindingSeverity.WARNING, failure_message())]
                elif license_info.license in ["MIT", "Apache-2.0", "BSD-3-Clause"]:
                    return [(FindingSeverity.WARNING, f"Package {package} has license {license_info.license}")]
                elif license_info.license in ["GPL-3.0", "AGPL-3.0"]:
                    return [(FindingSeverity.CRITICAL, f"Package {package} has license {license_info.license}")]
        except Exception as e:
            _log.warning(f"License resolution failed for package {package}: {e}")
            return [(FindingSeverity.WARNING, failure_message())]


def load_verifier() -> PackageVerifier:
    return LicenseVerifier()
