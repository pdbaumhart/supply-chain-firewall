import requests

from scfw.verifiers.license_resolver.license_base import LicenseInfo


class PyPiLicenseInfo(LicenseInfo):
	"""
	Represents license information for a PyPI package version.
	"""
	@classmethod
	def from_json(cls, package_name: str, version: str, pypi_json: dict) -> "PyPiLicenseInfo":
		info = pypi_json.get("info", {})
		license = info.get("license")
		return cls(name=package_name, version=version, license=license)

class PyPiLicenseResolver:
	"""
	Resolves license information for PyPI packages using the PyPI API.
	"""
	PYPI_API_URL = "https://pypi.org/pypi"

	@staticmethod
	def fetch_license(package_name: str, version: str) -> PyPiLicenseInfo:
		"""
		Fetch license info for a given package and version from PyPI API.
		"""
		url = f"{PyPiLicenseResolver.PYPI_API_URL}/{package_name}/{version}/json"
		response = requests.get(url, timeout=10)
		if response.status_code == 200:
			pypi_json = response.json()
			return PyPiLicenseInfo.from_json(package_name, version, pypi_json)
		else:
			return PyPiLicenseInfo(package_name, version, None)
