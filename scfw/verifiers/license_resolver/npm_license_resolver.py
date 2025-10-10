import requests

from scfw.verifiers.license_resolver.license_base import LicenseInfo


class NpmLicenseInfo(LicenseInfo):
	"""
	Represents license information for an NPM package version.
	"""
	@classmethod
	def from_json(cls, package_name: str, version: str, npm_json: dict) -> "NpmLicenseInfo":
		license = npm_json.get("license")
		return cls(name=package_name, version=version, license=license)

class NpmLicenseResolver:
	"""
	Resolves license information for NPM packages using the npm registry API.
	"""
	NPM_REGISTRY_URL = "https://registry.npmjs.org"

	@staticmethod
	def fetch_license(package_name: str, version: str) -> NpmLicenseInfo:
		"""
		Fetch license info for a given package and version from npm registry.
		"""
		print('hello')
		url = f"{NpmLicenseResolver.NPM_REGISTRY_URL}/{package_name}/{version}"
		response = requests.get(url, timeout=10)
		response.raise_for_status()
		if response.status_code == 200:
			npm_json = response.json()
			return NpmLicenseInfo.from_json(package_name, version, npm_json)
		else:
			return NpmLicenseInfo(package_name, version, None)
