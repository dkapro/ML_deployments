import sys

sys.path.append("C:\\KS_AI_JLR_18\\ML_deployments\\production_model_package\\")
import logging

from regression_model.config.core import PACKAGE_ROOT, config

logging.getLogger(config.app_config.package_name).addHandler(logging.NullHandler())

with open(PACKAGE_ROOT / "VERSION") as version_file:
    __version__ = version_file.read().strip()

    