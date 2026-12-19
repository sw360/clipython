# -------------------------------------------------------------------------------
# (c) 2019-2024 Siemens AG
# All Rights Reserved.
# Author: thomas.graf@siemens.com
#
# Licensed under the MIT license.
# SPDX-License-Identifier: MIT
# -------------------------------------------------------------------------------

# isort: skip_file
from importlib.metadata import PackageNotFoundError, version

try:
    # the version is only maintained in pyproject.toml
    __version__ = version("cli_support")
except PackageNotFoundError:  # pragma: no cover - not installed, e.g. plain source checkout
    __version__ = "unknown"

from .cli_copyright import CliCopyright
from .cli_export_restriction import CliExportRestriction
from .cli_license import CliLicense
from .cli_obligation import CliObligation
from .cli_external_id import CliExternalId
from .cli_irrelevant_files import CliIrrelevantFiles
from .cli_assessment_summary import CliAssessmentSummary
from .cli_general_information import CliGeneralInformation
from .CLI import CliFile
from .license_tools import LicenseTools

__all__ = ["CliCopyright",
           "CliExportRestriction",
           "CliLicense",
           "CliObligation",
           "CliExternalId",
           "CliIrrelevantFiles",
           "CliAssessmentSummary",
           "CliGeneralInformation",
           "CliFile",
           "LicenseTools"]
