"""
General SECA configuration.

Pedro Figueira
"""

# ----------------------------------------------------------------------
# External-service retry configuration
# ----------------------------------------------------------------------

# SIMBAD configuration
SIMBAD_SERVER = "simbad.harvard.edu"
#SIMBAD_SERVER = "simbad.cds.unistra.fr"
SIMBAD_TIMEOUT = 30

MAX_RETRIES = 3
RETRY_DELAY = 5.0   # seconds