from astroquery.gaia import Gaia

source_id = 2452378776434477184

query = f"""
SELECT
    source_id,
    designation,
    ra,
    dec,
    phot_g_mean_mag,
    teff_gspphot,
    parallax
FROM gaiadr3.gaia_source
WHERE source_id = {source_id}
"""

job = Gaia.launch_job(query)
print(job.get_results())
